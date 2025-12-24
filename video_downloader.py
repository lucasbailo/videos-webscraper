#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Download de Vídeos de Exercícios
Suporte para YouTube, Vimeo, Pixabay e Pexels
"""

import os
import json
import asyncio
import aiohttp
import yt_dlp
import requests
from pathlib import Path
from tqdm import tqdm
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor
import logging
from datetime import datetime

from config import Config
from exercise_mapping import ExerciseMapper

class VideoDownloader:
    def __init__(self):
        self.config = Config()
        self.mapper = ExerciseMapper()
        self.config.create_directories()
        self.config.load_env_file()
        self.setup_logging()
        
    def setup_logging(self):
        """Configura sistema de logs"""
        log_file = self.config.LOGS_DIR / f"download_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def get_youtube_urls(self, search_query, max_results=5):
        """Busca vídeos no YouTube"""
        try:
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'extract_flat': True,
            }
            
            search_url = f"ytsearch{max_results}:{search_query}"
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                search_results = ydl.extract_info(search_url, download=False)
                
                urls = []
                if 'entries' in search_results:
                    for entry in search_results['entries']:
                        if entry and entry.get('duration', 0) <= self.config.DOWNLOAD_CONFIG['max_duration']:
                            urls.append(f"https://www.youtube.com/watch?v={entry['id']}")
                            
                return urls
                
        except Exception as e:
            self.logger.error(f"Erro na busca YouTube: {e}")
            return []

    def filter_video_quality(self, url):
        """Verifica qualidade do vídeo antes do download"""
        try:
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                # Verifica duração
                duration = info.get('duration', 0)
                if duration > self.config.DOWNLOAD_CONFIG['max_duration']:
                    return False, "Muito longo"
                    
                if duration < self.config.DOWNLOAD_CONFIG['min_duration']:
                    return False, "Muito curto"
                
                # Verifica termos na blacklist
                title = info.get('title', '').lower()
                description = info.get('description', '').lower()
                
                for blacklist_term in self.config.BLACKLIST_TERMS:
                    if blacklist_term in title or blacklist_term in description:
                        return False, f"Contém termo inadequado: {blacklist_term}"
                
                return True, "OK"
                
        except Exception as e:
            return False, f"Erro na verificação: {e}"

    def download_single_video(self, url, output_path, filename):
        """Download de um único vídeo"""
        try:
            # Verifica qualidade primeiro
            is_valid, reason = self.filter_video_quality(url)
            if not is_valid:
                self.logger.warning(f"Vídeo rejeitado - {reason}: {url}")
                return False
            
            # Configura opções do yt-dlp
            ydl_opts = self.config.YT_DLP_OPTS.copy()
            ydl_opts['outtmpl'] = str(output_path / f"{filename}.%(ext)s")
            
            # Progress hook
            def progress_hook(d):
                if d['status'] == 'downloading':
                    try:
                        percent = d.get('_percent_str', 'N/A')
                        speed = d.get('_speed_str', 'N/A')
                        print(f"\r{filename}: {percent} - {speed}", end='', flush=True)
                    except:
                        pass
                elif d['status'] == 'finished':
                    print(f"\n[OK] {filename} - Download concluido!")
            
            ydl_opts['progress_hooks'] = [progress_hook]
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
                
            self.logger.info(f"Download bem-sucedido: {filename}")
            return True
            
        except Exception as e:
            self.logger.error(f"Erro no download de {filename}: {e}")
            return False

    async def search_pixabay_videos(self, query, per_page=10):
        """Busca vídeos no Pixabay"""
        if not self.config.APIS['pixabay_api_key']:
            return []
            
        try:
            url = "https://pixabay.com/api/videos/"
            params = {
                'key': self.config.APIS['pixabay_api_key'],
                'q': quote(query),
                'video_type': 'film',
                'category': 'sports',
                'per_page': per_page,
                'safesearch': 'true',
                'duration': 'short'
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        videos = []
                        
                        for hit in data.get('hits', []):
                            if hit.get('duration', 0) <= self.config.DOWNLOAD_CONFIG['max_duration']:
                                videos.append({
                                    'url': hit['videos']['medium']['url'],
                                    'title': hit.get('tags', query),
                                    'duration': hit.get('duration', 0)
                                })
                        
                        return videos
                        
        except Exception as e:
            self.logger.error(f"Erro na busca Pixabay: {e}")
            
        return []

    async def search_pexels_videos(self, query, per_page=10):
        """Busca vídeos no Pexels"""
        if not self.config.APIS['pexels_api_key']:
            return []
            
        try:
            url = "https://api.pexels.com/videos/search"
            headers = {
                'Authorization': self.config.APIS['pexels_api_key']
            }
            params = {
                'query': query,
                'per_page': per_page,
                'orientation': 'landscape'
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        videos = []
                        
                        for video in data.get('videos', []):
                            duration = video.get('duration', 0)
                            if duration <= self.config.DOWNLOAD_CONFIG['max_duration']:
                                # Pega a qualidade HD se disponível
                                video_files = video.get('video_files', [])
                                hd_video = next((v for v in video_files if v.get('quality') == 'hd'), None)
                                
                                if hd_video:
                                    videos.append({
                                        'url': hd_video['link'],
                                        'title': f"pexels_{video.get('id', '')}",
                                        'duration': duration
                                    })
                        
                        return videos
                        
        except Exception as e:
            self.logger.error(f"Erro na busca Pexels: {e}")
            
        return []

    async def download_direct_video(self, video_info, output_path, filename):
        """Download direto de vídeo (Pixabay, Pexels)"""
        try:
            url = video_info['url']
            file_path = output_path / f"{filename}.mp4"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    if response.status == 200:
                        total_size = int(response.headers.get('content-length', 0))
                        
                        with open(file_path, 'wb') as f:
                            downloaded = 0
                            async for chunk in response.content.iter_chunked(8192):
                                f.write(chunk)
                                downloaded += len(chunk)
                                
                                if total_size > 0:
                                    progress = (downloaded / total_size) * 100
                                    print(f"\r{filename}: {progress:.1f}%", end='', flush=True)
                        
                        print(f"\n[OK] {filename} - Download concluído!")
                        self.logger.info(f"Download direto bem-sucedido: {filename}")
                        return True
                        
        except Exception as e:
            self.logger.error(f"Erro no download direto de {filename}: {e}")
            
        return False

    def download_exercise_videos(self, exercise_ids=None, max_videos_per_exercise=2):
        """Download de vídeos para exercícios específicos"""
        if exercise_ids is None:
            exercise_ids = list(self.mapper.exercises.keys())
        
        total_exercises = len(exercise_ids)
        self.logger.info(f"Iniciando download de {total_exercises} exercícios")
        
        with ThreadPoolExecutor(max_workers=self.config.DOWNLOAD_CONFIG['concurrent_downloads']) as executor:
            for i, exercise_id in enumerate(exercise_ids):
                if exercise_id not in self.mapper.exercises:
                    continue
                    
                exercise = self.mapper.exercises[exercise_id]
                filename = self.mapper.get_filename(exercise_id, include_english=False)
                
                # Determina pasta de destino
                category_folder = self.config.CATEGORIES.get(exercise['category'], 'outros')
                output_path = self.config.VIDEOS_DIR / category_folder
                output_path.mkdir(exist_ok=True)
                
                print(f"\n[{i+1}/{total_exercises}] Processando: {exercise['pt']}")
                
                # Verifica se já existe
                existing_files = list(output_path.glob(f"{exercise_id:03d}_*"))
                if existing_files:
                    print(f">> Ja existe: {existing_files[0].name}")
                    continue

                # Busca vídeos
                success = False
                search_terms = self.mapper.get_search_terms(exercise_id)

                for search_term in search_terms[:3]:  # Tenta os 3 primeiros termos
                    if success:
                        break

                    print(f"[Busca] {search_term}")
                    
                    # YouTube primeiro
                    youtube_urls = self.get_youtube_urls(search_term, 3)
                    
                    for url in youtube_urls:
                        try:
                            future = executor.submit(
                                self.download_single_video, 
                                url, 
                                output_path, 
                                filename
                            )
                            
                            if future.result(timeout=120):  # 2 minutos timeout
                                success = True
                                break
                                
                        except Exception as e:
                            self.logger.error(f"Erro no download: {e}")
                            continue
                
                if not success:
                    # Tenta fontes alternativas assíncronas
                    asyncio.run(self._try_alternative_sources(
                        exercise, search_terms[0], output_path, filename
                    ))

    async def _try_alternative_sources(self, exercise, search_term, output_path, filename):
        """Tenta fontes alternativas de vídeo"""
        try:
            # Pixabay
            pixabay_videos = await self.search_pixabay_videos(search_term, 3)
            
            for video in pixabay_videos:
                if await self.download_direct_video(video, output_path, filename):
                    return True
            
            # Pexels
            pexels_videos = await self.search_pexels_videos(search_term, 3)
            
            for video in pexels_videos:
                if await self.download_direct_video(video, output_path, filename):
                    return True
                    
        except Exception as e:
            self.logger.error(f"Erro nas fontes alternativas: {e}")
            
        print(f"[ERRO] Nenhum vídeo encontrado para: {exercise['pt']}")
        return False

    def download_by_category(self, category):
        """Download por categoria específica"""
        category_exercises = self.mapper.get_category_exercises(category)
        exercise_ids = list(category_exercises.keys())
        
        print(f"[Lista] Baixando {len(exercise_ids)} exercícios da categoria: {category}")
        self.download_exercise_videos(exercise_ids)

    def download_range(self, start_id, end_id):
        """Download por faixa de IDs"""
        exercise_ids = list(range(start_id, end_id + 1))
        exercise_ids = [eid for eid in exercise_ids if eid in self.mapper.exercises]
        
        print(f"[Lista] Baixando exercícios {start_id} a {end_id}")
        self.download_exercise_videos(exercise_ids)

    def get_download_status(self):
        """Verifica status dos downloads"""
        total_exercises = len(self.mapper.exercises)
        downloaded = 0
        
        for category_folder in self.config.CATEGORIES.values():
            folder_path = self.config.VIDEOS_DIR / category_folder
            if folder_path.exists():
                downloaded += len(list(folder_path.glob("*.mp4")))
        
        print(f"[Status] Status: {downloaded}/{total_exercises} exercícios baixados")
        print(f"[Progresso] Progresso: {(downloaded/total_exercises)*100:.1f}%")
        
        return downloaded, total_exercises

if __name__ == "__main__":
    downloader = VideoDownloader()
    
    # Exemplo de uso
    print("[Video] Sistema de Download de Vídeos de Exercícios")
    print("=" * 50)
    
    # Mostra status atual
    downloader.get_download_status()
    
    # Download de teste (primeiros 5 exercícios)
    print("\n[Inicio] Iniciando download de teste...")
    downloader.download_range(1, 5)