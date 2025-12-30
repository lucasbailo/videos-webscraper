#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador de JSON Mock de Vídeos de Exercícios
Cria um JSON estruturado com URLs mockadas para uso em outras aplicações
"""

import json
from pathlib import Path
from datetime import datetime
from exercise_mapping import ExerciseMapper
from config import Config

class MockVideoGenerator:
    def __init__(self):
        self.mapper = ExerciseMapper()
        self.config = Config()

    def generate_mock_video_url(self, exercise_id, exercise_name, variant=1):
        """Gera uma URL mockada para o vídeo"""
        # Simula URLs de diferentes plataformas
        platforms = [
            "https://cdn.mockvideos.com/exercises",
            "https://storage.fitnessvids.io/videos",
            "https://media.workout-library.net/exercises"
        ]

        platform = platforms[variant % len(platforms)]
        filename = self.mapper.get_filename(exercise_id, include_category=True, include_english=True)

        return f"{platform}/{filename}.mp4"

    def generate_thumbnail_url(self, exercise_id):
        """Gera URL mockada para thumbnail"""
        filename = self.mapper.get_filename(exercise_id, include_category=True, include_english=True)
        return f"https://cdn.mockvideos.com/thumbnails/{filename}.jpg"

    def get_video_metadata(self, exercise_id):
        """Gera metadados completos para um exercício"""
        if exercise_id not in self.mapper.exercises:
            return None

        exercise = self.mapper.exercises[exercise_id]

        # Gera múltiplas variantes de vídeo (diferentes ângulos/qualidades)
        video_variants = []
        for i in range(1, 3):  # 2 variantes por exercício
            video_variants.append({
                "variant": i,
                "url": self.generate_mock_video_url(exercise_id, exercise['pt'], i),
                "quality": "720p" if i == 1 else "480p",
                "duration": self._generate_mock_duration(exercise_id),
                "size_mb": self._generate_mock_filesize(exercise_id, i),
                "format": "mp4"
            })

        return {
            "id": exercise_id,
            "name": {
                "pt": exercise['pt'],
                "en": exercise['en']
            },
            "category": exercise['category'],
            "equipment": exercise['equipment'],
            "videos": video_variants,
            "thumbnail": self.generate_thumbnail_url(exercise_id),
            "metadata": {
                "filename": self.mapper.get_filename(exercise_id, include_category=True, include_english=True),
                "folder": self.config.CATEGORIES.get(exercise['category'], 'outros'),
                "search_terms": self.mapper.get_search_terms(exercise_id)[:3]
            }
        }

    def _generate_mock_duration(self, exercise_id):
        """Gera duração mockada baseada no ID"""
        # Varia entre 8 e 25 segundos
        base = 8
        variation = (exercise_id * 7) % 18
        return base + variation

    def _generate_mock_filesize(self, exercise_id, variant):
        """Gera tamanho de arquivo mockado"""
        # 720p: 5-15 MB, 480p: 2-8 MB
        if variant == 1:  # 720p
            base = 5
            variation = (exercise_id * 3) % 10
            return round(base + variation, 1)
        else:  # 480p
            base = 2
            variation = (exercise_id * 2) % 6
            return round(base + variation, 1)

    def generate_full_json(self, output_file="exercise_videos_mock.json"):
        """Gera JSON completo com todos os exercícios"""
        print("[Gerando] Gerando JSON mockado de todos os exercícios...")

        all_exercises = []
        exercises_by_category = {}

        for exercise_id in sorted(self.mapper.exercises.keys()):
            exercise_data = self.get_video_metadata(exercise_id)

            if exercise_data:
                all_exercises.append(exercise_data)

                # Organiza por categoria
                category = exercise_data['category']
                if category not in exercises_by_category:
                    exercises_by_category[category] = []
                exercises_by_category[category].append(exercise_data)

        # Estrutura final do JSON
        mock_data = {
            "version": "1.0.0",
            "generated_at": datetime.now().isoformat(),
            "total_exercises": len(all_exercises),
            "categories": {
                "pernas": {"name": "Pernas & Glúteos", "folder": "01_Pernas_Gluteos"},
                "peito": {"name": "Peito", "folder": "02_Peito"},
                "costas": {"name": "Costas", "folder": "03_Costas"},
                "ombros": {"name": "Ombros", "folder": "04_Ombros"},
                "biceps": {"name": "Bíceps", "folder": "05_Biceps"},
                "triceps": {"name": "Tríceps", "folder": "06_Triceps"},
                "core": {"name": "Core / Abdômen", "folder": "07_Core_Abdomen"}
            },
            "exercises": all_exercises,
            "exercises_by_category": exercises_by_category,
            "stats": {
                "total_exercises": len(all_exercises),
                "by_category": {
                    category: len(exercises)
                    for category, exercises in exercises_by_category.items()
                },
                "total_video_variants": len(all_exercises) * 2,
                "total_mock_size_mb": sum(
                    sum(v['size_mb'] for v in ex['videos'])
                    for ex in all_exercises
                )
            }
        }

        # Salva o JSON
        output_path = Path(output_file)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(mock_data, f, ensure_ascii=False, indent=2)

        print(f"[OK] JSON mockado gerado com sucesso!")
        print(f"[Arquivo] Salvo em: {output_path.absolute()}")
        print(f"\n[Stats] Estatísticas:")
        print(f"  • Total de exercícios: {mock_data['stats']['total_exercises']}")
        print(f"  • Total de variantes de vídeo: {mock_data['stats']['total_video_variants']}")
        print(f"  • Tamanho total simulado: {mock_data['stats']['total_mock_size_mb']:.1f} MB")
        print(f"\n[Categorias]:")
        for category, count in mock_data['stats']['by_category'].items():
            print(f"  • {category.capitalize()}: {count} exercícios")

        return mock_data

    def generate_category_json(self, category, output_file=None):
        """Gera JSON apenas para uma categoria específica"""
        if output_file is None:
            output_file = f"exercise_videos_mock_{category}.json"

        print(f"[Gerando] Gerando JSON mockado para categoria: {category}")

        category_exercises = self.mapper.get_category_exercises(category)
        exercises_data = []

        for exercise_id in sorted(category_exercises.keys()):
            exercise_data = self.get_video_metadata(exercise_id)
            if exercise_data:
                exercises_data.append(exercise_data)

        mock_data = {
            "category": category,
            "category_name": self.config.CATEGORIES.get(category, category),
            "generated_at": datetime.now().isoformat(),
            "total_exercises": len(exercises_data),
            "exercises": exercises_data
        }

        # Salva o JSON
        output_path = Path(output_file)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(mock_data, f, ensure_ascii=False, indent=2)

        print(f"[OK] JSON da categoria '{category}' gerado!")
        print(f"[Arquivo] Salvo em: {output_path.absolute()}")
        print(f"[Total] {len(exercises_data)} exercícios")

        return mock_data

    def generate_compact_json(self, output_file="exercise_videos_mock_compact.json"):
        """Gera versão compacta do JSON (apenas URLs e nomes)"""
        print("[Gerando] Gerando JSON compacto...")

        compact_data = {}

        for exercise_id in sorted(self.mapper.exercises.keys()):
            exercise = self.mapper.exercises[exercise_id]
            compact_data[exercise_id] = {
                "name": exercise['pt'],
                "name_en": exercise['en'],
                "category": exercise['category'],
                "video_url": self.generate_mock_video_url(exercise_id, exercise['pt'], 1),
                "thumbnail": self.generate_thumbnail_url(exercise_id)
            }

        output_path = Path(output_file)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(compact_data, f, ensure_ascii=False, indent=2)

        print(f"[OK] JSON compacto gerado!")
        print(f"[Arquivo] Salvo em: {output_path.absolute()}")

        return compact_data

def main():
    """Função principal"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Gerador de JSON Mock de Vídeos de Exercícios",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python generate_mock_json.py                    # Gera JSON completo
  python generate_mock_json.py --category pernas  # Gera JSON de uma categoria
  python generate_mock_json.py --compact          # Gera versão compacta
  python generate_mock_json.py --all              # Gera todas as versões
        """
    )

    parser.add_argument('--category',
                       choices=['pernas', 'peito', 'costas', 'ombros', 'biceps', 'triceps', 'core'],
                       help='Gera JSON apenas para uma categoria')

    parser.add_argument('--compact', action='store_true',
                       help='Gera versão compacta do JSON')

    parser.add_argument('--all', action='store_true',
                       help='Gera todas as versões (completo, compacto e por categoria)')

    parser.add_argument('--output', '-o', type=str,
                       help='Nome do arquivo de saída')

    args = parser.parse_args()

    generator = MockVideoGenerator()

    try:
        if args.all:
            # Gera todas as versões
            print("[Iniciando] Gerando todas as versões do JSON...\n")

            # JSON completo
            generator.generate_full_json()
            print()

            # JSON compacto
            generator.generate_compact_json()
            print()

            # JSONs por categoria
            categories = ['pernas', 'peito', 'costas', 'ombros', 'biceps', 'triceps', 'core']
            for category in categories:
                generator.generate_category_json(category)
                print()

            print("[Concluído] Todas as versões foram geradas com sucesso!")

        elif args.category:
            # Gera apenas uma categoria
            output_file = args.output or f"exercise_videos_mock_{args.category}.json"
            generator.generate_category_json(args.category, output_file)

        elif args.compact:
            # Gera versão compacta
            output_file = args.output or "exercise_videos_mock_compact.json"
            generator.generate_compact_json(output_file)

        else:
            # Gera JSON completo (padrão)
            output_file = args.output or "exercise_videos_mock.json"
            generator.generate_full_json(output_file)

    except Exception as e:
        print(f"\n[ERRO] Erro ao gerar JSON: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
