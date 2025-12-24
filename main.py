#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema Principal de Download de Vídeos de Exercícios
Interface de linha de comando para gerenciar downloads
"""

import argparse
import sys
from pathlib import Path

from video_downloader import VideoDownloader
from exercise_mapping import ExerciseMapper
from config import Config

def main():
    parser = argparse.ArgumentParser(
        description="Sistema de Download de Vídeos de Exercícios",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python main.py --all                    # Baixa todos os 200 exercícios
  python main.py --range 1 40            # Baixa exercícios 1 a 40 (pernas)
  python main.py --category pernas       # Baixa apenas categoria pernas
  python main.py --ids 1 5 10 15        # Baixa exercícios específicos
  python main.py --status               # Mostra status dos downloads
  python main.py --setup                # Configura estrutura inicial
        """
    )
    
    # Argumentos principais
    parser.add_argument('--all', action='store_true',
                       help='Baixa todos os 200 exercícios')
    
    parser.add_argument('--range', type=int, nargs=2, metavar=('START', 'END'),
                       help='Baixa exercícios em uma faixa (ex: 1 40)')
    
    parser.add_argument('--category', choices=['pernas', 'peito', 'costas', 'ombros', 'biceps', 'triceps', 'core'],
                       help='Baixa exercícios de uma categoria específica')
    
    parser.add_argument('--ids', type=int, nargs='+', metavar='ID',
                       help='Baixa exercícios por IDs específicos (ex: 1 5 10)')
    
    parser.add_argument('--status', action='store_true',
                       help='Mostra status atual dos downloads')
    
    parser.add_argument('--setup', action='store_true',
                       help='Configura estrutura inicial do projeto')
    
    parser.add_argument('--list-exercises', action='store_true',
                       help='Lista todos os exercícios disponíveis')
    
    # Configurações opcionais
    parser.add_argument('--max-videos', type=int, default=2,
                       help='Máximo de vídeos por exercício (padrão: 2)')
    
    parser.add_argument('--quality', choices=['720p', '480p', '360p'], default='720p',
                       help='Qualidade preferida dos vídeos (padrão: 720p)')
    
    parser.add_argument('--concurrent', type=int, default=3,
                       help='Downloads simultâneos (padrão: 3)')
    
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Modo verboso (mais detalhes)')
    
    args = parser.parse_args()
    
    # Se nenhum argumento foi fornecido, mostra help
    if len(sys.argv) == 1:
        parser.print_help()
        return
    
    # Inicializa sistema
    try:
        downloader = VideoDownloader()
        mapper = ExerciseMapper()
        
        # Configura opções baseado nos argumentos
        if args.concurrent:
            downloader.config.DOWNLOAD_CONFIG['concurrent_downloads'] = args.concurrent
        
        if args.quality:
            downloader.config.DOWNLOAD_CONFIG['preferred_quality'] = args.quality
    
    except Exception as e:
        print(f"[ERRO] Erro ao inicializar sistema: {e}")
        return 1
    
    # Executa comando baseado nos argumentos
    try:
        if args.setup:
            setup_project()
            
        elif args.status:
            downloaded, total = downloader.get_download_status()
            show_detailed_status(downloader, mapper)
            
        elif args.list_exercises:
            list_all_exercises(mapper)
            
        elif args.all:
            print("[Inicio] Iniciando download de TODOS os 200 exercícios...")
            confirm = input("Confirma? Isso pode levar várias horas (s/N): ")
            if confirm.lower() in ['s', 'sim', 'y', 'yes']:
                downloader.download_exercise_videos()
            else:
                print("[ERRO] Cancelado pelo usuário")
                
        elif args.range:
            start, end = args.range
            if start < 1 or end > 200 or start > end:
                print("[ERRO] Faixa inválida. Use valores entre 1 e 200")
                return 1
            downloader.download_range(start, end)
            
        elif args.category:
            downloader.download_by_category(args.category)
            
        elif args.ids:
            valid_ids = [id for id in args.ids if 1 <= id <= 200]
            if not valid_ids:
                print("[ERRO] Nenhum ID válido fornecido (1-200)")
                return 1
            downloader.download_exercise_videos(valid_ids, args.max_videos)
            
        else:
            print("[ERRO] Nenhuma ação especificada. Use --help para ver opções")
            return 1
            
    except KeyboardInterrupt:
        print("\n\n[Pausa]  Download interrompido pelo usuário")
        return 130
    except Exception as e:
        print(f"\n[ERRO] Erro durante execução: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1
    
    print("\n[OK] Operação concluída!")
    return 0

def setup_project():
    """Configura estrutura inicial do projeto"""
    print("[Config] Configurando estrutura do projeto...")
    
    try:
        Config.create_directories()
        print("[OK] Diretórios criados")
        
        # Cria arquivo .env se não existir
        env_file = Path(".env")
        if not env_file.exists():
            env_content = """# APIs de vídeo (opcional - melhora qualidade das buscas)
YOUTUBE_API_KEY=
VIMEO_ACCESS_TOKEN=
PIXABAY_API_KEY=
PEXELS_API_KEY=

# Configurações
MAX_CONCURRENT_DOWNLOADS=3
PREFERRED_VIDEO_QUALITY=720p
"""
            with open(env_file, 'w', encoding='utf-8') as f:
                f.write(env_content)
            print("[OK] Arquivo .env criado")
        
        # Gera mapeamento JSON
        mapper = ExerciseMapper()
        mapper.export_mapping("exercise_mapping.json")
        print("[OK] Mapeamento de exercícios exportado")
        
        print("\n[Alvo] Projeto configurado! Próximos passos:")
        print("1. (Opcional) Configure APIs no arquivo .env para melhor qualidade")
        print("2. Execute: python main.py --status para ver status")
        print("3. Execute: python main.py --range 1 10 para testar com 10 exercícios")
        
    except Exception as e:
        print(f"[ERRO] Erro na configuração: {e}")

def show_detailed_status(downloader, mapper):
    """Mostra status detalhado por categoria"""
    print("\n[Status] Status detalhado por categoria:")
    print("=" * 60)
    
    for category, folder in Config.CATEGORIES.items():
        category_exercises = mapper.get_category_exercises(category)
        total_category = len(category_exercises)
        
        folder_path = Config.VIDEOS_DIR / folder
        downloaded_category = 0
        
        if folder_path.exists():
            downloaded_category = len(list(folder_path.glob("*.mp4")))
        
        percentage = (downloaded_category / total_category) * 100 if total_category > 0 else 0
        
        print(f"{category.capitalize():12} | {downloaded_category:3}/{total_category:3} | {percentage:5.1f}%")

def list_all_exercises(mapper):
    """Lista todos os exercícios disponíveis"""
    print("\n[Lista] Lista de todos os exercícios:")
    print("=" * 80)
    
    current_category = None
    
    for exercise_id in sorted(mapper.exercises.keys()):
        exercise = mapper.exercises[exercise_id]
        
        # Separador por categoria
        if exercise['category'] != current_category:
            current_category = exercise['category']
            print(f"\n[Tag]  {current_category.upper()}")
            print("-" * 40)
        
        filename = mapper.get_filename(exercise_id, include_category=False)
        print(f"{exercise_id:3}. {exercise['pt']} ({exercise['en']})")

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)