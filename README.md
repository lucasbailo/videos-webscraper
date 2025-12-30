# 🎬 VideoWebScrap - Sistema de Download de Vídeos de Exercícios - Essa é a versão de Downloads

Sistema automatizado para baixar vídeos curtos de exercícios de academia a partir de múltiplas fontes da web, organizados de forma inteligente para uso em aplicativos fitness.

## 🎯 Funcionalidades

- ✅ **200 exercícios organizados** por grupo muscular
- ✅ **Múltiplas fontes**: YouTube, Vimeo, Pixabay, Pexels
- ✅ **Nomenclatura inteligente**: IDs + português + inglês
- ✅ **Filtros de qualidade**: duração, resolução, conteúdo adequado
- ✅ **Downloads paralelos** configuráveis
- ✅ **Sistema escalável** para adicionar novos exercícios

## 📁 Estrutura do Projeto

```
VideoWebScrap/
├── 📄 main.py                    # Interface principal
├── 📄 video_downloader.py        # Sistema de download
├── 📄 exercise_mapping.py        # Mapeamento dos exercícios
├── 📄 config.py                  # Configurações
├── 📄 requirements.txt           # Dependências
├── 📄 TOP_200_Exercícios.md     # Lista original
├── 📄 .env                       # Configurações de API (criado no setup)
├── 📂 videos/                    # Vídeos baixados
│   ├── 📂 01_Pernas_Gluteos/
│   ├── 📂 02_Peito/
│   ├── 📂 03_Costas/
│   ├── 📂 04_Ombros/
│   ├── 📂 05_Biceps/
│   ├── 📂 06_Triceps/
│   └── 📂 07_Core_Abdomen/
├── 📂 logs/                      # Logs de execução
└── 📂 temp/                      # Arquivos temporários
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