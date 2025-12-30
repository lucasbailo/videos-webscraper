# 🎬 VideoWebScrap - Sistema de Download de Vídeos de Exercícios

Sistema automatizado para baixar vídeos curtos de exercícios de academia a partir de múltiplas fontes da web, organizados de forma inteligente para uso em aplicativos fitness.

## 🎯 Funcionalidades

### Modo Download (Branch Main)
- ✅ **200 exercícios organizados** por grupo muscular
- ✅ **Múltiplas fontes**: YouTube, Vimeo, Pixabay, Pexels
- ✅ **Nomenclatura inteligente**: IDs + português + inglês
- ✅ **Filtros de qualidade**: duração, resolução, conteúdo adequado
- ✅ **Downloads paralelos** configuráveis
- ✅ **Sistema escalável** para adicionar novos exercícios

### Modo Mock JSON (Branch Dev)
- ✅ **Geração de JSON mockado** sem download de vídeos
- ✅ **URLs simuladas** para uso em desenvolvimento
- ✅ **Metadados completos** de cada exercício
- ✅ **Múltiplos formatos** de JSON (completo, compacto, por categoria)
- ✅ **API Mock pronta** para integração em aplicativos

## 📁 Estrutura do Projeto

```
VideoWebScrap/
├── 📄 main.py                      # Interface principal (download)
├── 📄 generate_mock_json.py        # Gerador de JSON mockado
├── 📄 video_downloader.py          # Sistema de download
├── 📄 exercise_mapping.py          # Mapeamento dos exercícios
├── 📄 config.py                    # Configurações
├── 📄 requirements.txt             # Dependências
├── 📄 TOP_200_Exercícios.md       # Lista original
├── 📄 .env                         # Configurações de API (criado no setup)
├── 📄 exercise_videos_mock.json    # JSON mockado completo (gerado)
├── 📂 videos/                      # Vídeos baixados
│   ├── 📂 01_Pernas_Gluteos/
│   ├── 📂 02_Peito/
│   ├── 📂 03_Costas/
│   ├── 📂 04_Ombros/
│   ├── 📂 05_Biceps/
│   ├── 📂 06_Triceps/
│   └── 📂 07_Core_Abdomen/
├── 📂 logs/                        # Logs de execução
└── 📂 temp/                        # Arquivos temporários
```

## 🚀 Instalação e Uso

### 1️⃣ Preparação do Ambiente

```bash
# Instalar dependências
pip install -r requirements.txt

# Configurar estrutura inicial
python main.py --setup
```

### 2️⃣ Configuração de APIs (Opcional)

Edite o arquivo `.env` com suas chaves de API para melhor qualidade:

```env
# YouTube Data API v3 (melhor busca)
YOUTUBE_API_KEY=sua_chave_aqui

# Vimeo API (vídeos HD)
VIMEO_ACCESS_TOKEN=seu_token_aqui

# Pixabay API (vídeos gratuitos)
PIXABAY_API_KEY=sua_chave_aqui

# Pexels API (vídeos profissionais)
PEXELS_API_KEY=sua_chave_aqui
```

### 3️⃣ Exemplos de Uso

```bash
# Ver status atual
python main.py --status

# Baixar exercícios de teste (1-10)
python main.py --range 1 10

# Baixar categoria específica
python main.py --category pernas

# Baixar exercícios específicos
python main.py --ids 1 5 10 15 20

# Baixar TODOS os 200 exercícios
python main.py --all

# Listar todos os exercícios
python main.py --list-exercises
```

---

## 🎭 Gerador de JSON Mockado (Novo!)

Gere JSONs bem organizados com URLs mockadas de vídeos **sem precisar baixá-los**. Perfeito para desenvolvimento e testes!

### 📋 Exemplos de Uso

```bash
# Gerar JSON completo de todos os exercícios
python generate_mock_json.py

# Gerar JSON de uma categoria específica
python generate_mock_json.py --category pernas

# Gerar versão compacta (apenas URLs e nomes)
python generate_mock_json.py --compact

# Gerar todas as versões (completo + compacto + por categoria)
python generate_mock_json.py --all

# Especificar arquivo de saída customizado
python generate_mock_json.py --output meus_exercicios.json
```

### 📊 Estrutura do JSON Gerado

#### JSON Completo (`exercise_videos_mock.json`)
```json
{
  "version": "1.0.0",
  "generated_at": "2025-12-30T10:30:00",
  "total_exercises": 200,
  "categories": { ... },
  "exercises": [
    {
      "id": 1,
      "name": {
        "pt": "Agachamento",
        "en": "Squat"
      },
      "category": "pernas",
      "equipment": ["Barra", "Halteres", "Peso Corporal", "Smith Machine"],
      "videos": [
        {
          "variant": 1,
          "url": "https://cdn.mockvideos.com/exercises/001_pernas_agachamento_squat.mp4",
          "quality": "720p",
          "duration": 15,
          "size_mb": 8.5,
          "format": "mp4"
        },
        {
          "variant": 2,
          "url": "https://storage.fitnessvids.io/videos/001_pernas_agachamento_squat.mp4",
          "quality": "480p",
          "duration": 15,
          "size_mb": 4.2,
          "format": "mp4"
        }
      ],
      "thumbnail": "https://cdn.mockvideos.com/thumbnails/001_pernas_agachamento_squat.jpg",
      "metadata": {
        "filename": "001_pernas_agachamento_squat",
        "folder": "01_Pernas_Gluteos",
        "search_terms": ["Agachamento", "Squat", "Squat exercise"]
      }
    }
  ],
  "exercises_by_category": { ... },
  "stats": {
    "total_exercises": 200,
    "by_category": {
      "pernas": 40,
      "peito": 30,
      "costas": 35,
      "ombros": 30,
      "biceps": 20,
      "triceps": 20,
      "core": 25
    },
    "total_video_variants": 400,
    "total_mock_size_mb": 2456.8
  }
}
```

#### JSON Compacto (`exercise_videos_mock_compact.json`)
```json
{
  "1": {
    "name": "Agachamento",
    "name_en": "Squat",
    "category": "pernas",
    "video_url": "https://cdn.mockvideos.com/exercises/001_pernas_agachamento_squat.mp4",
    "thumbnail": "https://cdn.mockvideos.com/thumbnails/001_pernas_agachamento_squat.jpg"
  },
  "2": { ... }
}
```

### 💡 Casos de Uso

#### 1. API Mock para Desenvolvimento Frontend
```javascript
// Carregar JSON mockado na sua aplicação
const exercises = await fetch('exercise_videos_mock.json').then(r => r.json());

// Filtrar por categoria
const legExercises = exercises.exercises.filter(ex => ex.category === 'pernas');

// Carregar vídeo mockado
const videoUrl = exercises.exercises[0].videos[0].url;
videoPlayer.src = videoUrl;
```

#### 2. Testes Automatizados
```python
import json

# Carregar dados mockados para testes
with open('exercise_videos_mock.json') as f:
    mock_data = json.load(f)

# Testar lógica sem depender de vídeos reais
assert len(mock_data['exercises']) == 200
assert mock_data['exercises'][0]['name']['pt'] == 'Agachamento'
```

#### 3. Protótipos e Demonstrações
Use os JSONs gerados para criar protótipos rápidos de apps de fitness sem precisar de vídeos reais ou infraestrutura de backend.

### 🎨 Formatos Disponíveis

| Formato | Arquivo | Uso Recomendado |
|---------|---------|----------------|
| **Completo** | `exercise_videos_mock.json` | Desenvolvimento completo com metadados |
| **Compacto** | `exercise_videos_mock_compact.json` | Listagens simples, performance |
| **Por Categoria** | `exercise_videos_mock_pernas.json` | Carregamento sob demanda |

### 🔧 Integração com Aplicações

#### React/Next.js
```jsx
import exerciseData from './exercise_videos_mock.json';

function ExerciseList() {
  return (
    <div>
      {exerciseData.exercises.map(ex => (
        <div key={ex.id}>
          <h3>{ex.name.pt}</h3>
          <video src={ex.videos[0].url} poster={ex.thumbnail} />
        </div>
      ))}
    </div>
  );
}
```

#### Vue/Nuxt
```vue
<template>
  <div v-for="exercise in exercises" :key="exercise.id">
    <h3>{{ exercise.name.pt }}</h3>
    <video :src="exercise.videos[0].url" :poster="exercise.thumbnail"></video>
  </div>
</template>

<script setup>
import exerciseData from './exercise_videos_mock.json'
const exercises = exerciseData.exercises
</script>
```

#### Flutter/React Native
```dart
import 'dart:convert';
import 'package:flutter/services.dart';

final String jsonString = await rootBundle.loadString('assets/exercise_videos_mock.json');
final Map<String, dynamic> data = json.decode(jsonString);
final exercises = data['exercises'];
```

---

## 📝 Sistema de Nomenclatura

### Padrão dos Arquivos:
```
001_pernas_agachamento_squat.mp4
│   │      │           │
│   │      │           └── Nome em inglês
│   │      └══════════════ Nome em português (limpo)
│   └═══════════════════════ Categoria
└═══════════════════════════════ ID sequencial (001-200)
```

### Exemplos por Categoria:
```
📂 01_Pernas_Gluteos/
├── 001_pernas_agachamento_squat.mp4
├── 002_pernas_agachamento-com-barra-nas-costas_barbell-back-squat.mp4
└── ...

📂 02_Peito/
├── 041_peito_supino-reto_bench-press.mp4
├── 042_peito_supino-reto-com-barra_barbell-bench-press.mp4
└── ...

📂 03_Costas/
├── 071_costas_puxada-frontal_lat-pulldown.mp4
├── 072_costas_remada-curvada_bent-over-row.mp4
└── ...
```

## ⚙️ Configurações Avançadas

### Filtros de Qualidade Automáticos:
- **Duração**: 3-30 segundos
- **Qualidade**: Prioriza 720p, fallback 480p
- **Conteúdo**: Remove vídeos inadequados automaticamente
- **Formato**: Prioriza MP4

### Opções de Linha de Comando:
```bash
# Configurar downloads simultâneos
python main.py --concurrent 5 --range 1 20

# Alterar qualidade preferida
python main.py --quality 480p --category peito

# Modo verboso para debugging
python main.py --verbose --ids 1 2 3

# Máximo de vídeos por exercício
python main.py --max-videos 1 --range 1 50
```

## 🔍 Fontes de Vídeo

### Prioridade de Busca:
1. **YouTube** - Maior variedade, canais fitness profissionais
2. **Vimeo** - Vídeos de alta qualidade
3. **Pixabay** - Conteúdo gratuito e livre
4. **Pexels** - Vídeos profissionais

### Termos de Busca Inteligentes:
- Português: "exercício", "como fazer", "tutorial", "técnica"
- Inglês: "exercise", "how to", "proper form", "demonstration"
- Combinações com equipamentos e variações

## 📊 Monitoramento

### Ver Status Detalhado:
```bash
python main.py --status
```

### Logs Automáticos:
- Salvos em `logs/download_YYYYMMDD_HHMMSS.log`
- Incluem sucessos, falhas e estatísticas
- Úteis para debugging e monitoramento

## 🔄 Escalabilidade para Novos Exercícios

### Para Adicionar Novos Exercícios:

1. **Edite** `exercise_mapping.py`:
```python
# Adicione novos exercícios no dicionário
201: {"pt": "Novo Exercício", "en": "New Exercise", 
      "category": "categoria", "equipment": ["equipamento"]}
```

2. **Atualize** as categorias em `config.py` se necessário

3. **Execute** novamente:
```bash
python main.py --ids 201 202 203  # Para os novos exercícios
```

### Para Novos Projetos:
- Substitua `TOP_200_Exercícios.md` pela nova lista
- Ajuste `exercise_mapping.py` conforme a estrutura
- Reutilize todo o resto do sistema

## 🛠️ Troubleshooting

### Problemas Comuns:

**"Erro na busca YouTube"**
- Verifique conexão de internet
- Considere adicionar YouTube API key no .env

**"Nenhum vídeo encontrado"**
- Exercício pode ter nome muito específico
- Tente busca manual primeiro
- Verifique logs para detalhes

**"Downloads muito lentos"**
- Reduza `--concurrent` para 1-2
- Verifique velocidade da internet
- Use `--quality 480p` para arquivos menores

**"Erro de permissão"**
- Execute como administrador se necessário
- Verifique permissões da pasta

### Debug Avançado:
```bash
# Modo verboso
python main.py --verbose --ids 1

# Verificar logs
tail -f logs/download_*.log

# Testar configuração
python -c "from config import Config; Config.create_directories(); print('OK')"
```

## 📄 Licença

Sistema desenvolvido para fins educacionais e uso pessoal. Respeite os termos de serviço das fontes de vídeo utilizadas.

---

**🎯 Objetivo:** Facilitar a criação de bibliotecas de vídeos de exercícios organizadas e escaláveis para aplicativos fitness.