#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configurações do sistema de download de vídeos de exercícios
"""

import os
from pathlib import Path

class Config:
    # Diretórios
    BASE_DIR = Path(__file__).parent
    VIDEOS_DIR = BASE_DIR / "videos"
    LOGS_DIR = BASE_DIR / "logs"
    TEMP_DIR = BASE_DIR / "temp"
    
    # Estrutura de pastas por categoria
    CATEGORIES = {
        "pernas": "01_Pernas_Gluteos",
        "peito": "02_Peito", 
        "costas": "03_Costas",
        "ombros": "04_Ombros",
        "biceps": "05_Biceps",
        "triceps": "06_Triceps", 
        "core": "07_Core_Abdomen"
    }
    
    # Configurações de download
    DOWNLOAD_CONFIG = {
        "max_duration": 30,  # segundos
        "min_duration": 3,   # segundos
        "preferred_quality": "720p",
        "fallback_quality": "480p",
        "format_preference": ["mp4", "webm", "avi"],
        "max_file_size": "50MB",
        "concurrent_downloads": 3
    }
    
    # Configurações do yt-dlp
    YT_DLP_OPTS = {
        'format': 'best[height<=720][ext=mp4]/best[height<=720]/best[ext=mp4]/best',
        'outtmpl': str(VIDEOS_DIR / '%(category)s' / '%(filename)s.%(ext)s'),
        'writeinfojson': False,
        'writesubtitles': False,
        'writeautomaticsub': False,
        'ignoreerrors': True,
        'no_warnings': False,
        'extractflat': False,
        'writethumbnail': True,
        'embedsubs': False,
        'writesubtitles': False
    }
    
    # APIs de busca (você pode adicionar suas chaves aqui)
    APIS = {
        "youtube_api_key": os.getenv("YOUTUBE_API_KEY"),
        "vimeo_access_token": os.getenv("VIMEO_ACCESS_TOKEN"),
        "pixabay_api_key": os.getenv("PIXABAY_API_KEY"),
        "pexels_api_key": os.getenv("PEXELS_API_KEY")
    }
    
    # Fontes de vídeo prioritárias
    VIDEO_SOURCES = {
        "youtube": {
            "enabled": True,
            "priority": 1,
            "channels": [
                "@Calisthenic",
                "@AthleanXEspanol", 
                "@FitnessBlender",
                "@exercisecom",
                "@ScottHermanFitness"
            ]
        },
        "vimeo": {
            "enabled": True,
            "priority": 2
        },
        "pixabay": {
            "enabled": True,
            "priority": 3
        },
        "pexels": {
            "enabled": True,
            "priority": 4
        }
    }
    
    # Termos de busca em português e inglês
    SEARCH_MODIFIERS = {
        "pt": [
            "exercício",
            "como fazer",
            "tutorial", 
            "técnica",
            "execução",
            "movimento"
        ],
        "en": [
            "exercise",
            "how to",
            "tutorial",
            "technique", 
            "form",
            "workout",
            "demonstration"
        ]
    }
    
    # Filtros de qualidade
    QUALITY_FILTERS = [
        "HD", "4K", "tutorial", "proper form",
        "correct technique", "demonstration"
    ]
    
    # Blacklist de termos (para evitar vídeos inadequados)
    BLACKLIST_TERMS = [
        "fail", "funny", "compilation",
        "reaction", "review", "vs",
        "challenge", "extreme"
    ]
    
    @classmethod
    def create_directories(cls):
        """Cria os diretórios necessários"""
        cls.VIDEOS_DIR.mkdir(exist_ok=True)
        cls.LOGS_DIR.mkdir(exist_ok=True) 
        cls.TEMP_DIR.mkdir(exist_ok=True)
        
        # Cria subpastas por categoria
        for category_folder in cls.CATEGORIES.values():
            (cls.VIDEOS_DIR / category_folder).mkdir(exist_ok=True)
    
    @classmethod
    def get_video_path(cls, category, filename):
        """Retorna o caminho completo para um vídeo"""
        category_folder = cls.CATEGORIES.get(category, "outros")
        return cls.VIDEOS_DIR / category_folder / f"{filename}.mp4"
    
    @classmethod
    def load_env_file(cls):
        """Carrega variáveis do arquivo .env"""
        try:
            from dotenv import load_dotenv
            load_dotenv(cls.BASE_DIR / ".env")
        except ImportError:
            pass

# Exemplo de arquivo .env que você pode criar
ENV_TEMPLATE = """
# APIs de vídeo (opcional)
YOUTUBE_API_KEY=sua_chave_aqui
VIMEO_ACCESS_TOKEN=seu_token_aqui  
PIXABAY_API_KEY=sua_chave_aqui
PEXELS_API_KEY=sua_chave_aqui

# Configurações personalizadas
MAX_CONCURRENT_DOWNLOADS=3
PREFERRED_VIDEO_QUALITY=720p
"""

if __name__ == "__main__":
    Config.create_directories()
    print("Diretórios criados com sucesso!")
    
    # Cria arquivo .env de exemplo se não existir
    env_file = Config.BASE_DIR / ".env.example"
    if not env_file.exists():
        with open(env_file, 'w') as f:
            f.write(ENV_TEMPLATE)
        print("Arquivo .env.example criado!")