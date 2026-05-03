# RAG Local - Retrieval-Augmented Generation

Um projeto simples de **Retrieval-Augmented Generation (RAG)** que funciona completamente offline, permitindo fazer perguntas sobre documentos PDF utilizando modelos de IA locais.

## O que o projeto faz

1. **Carrega documentos PDF** - Processa arquivos PDF locais
2. **Divide em chunks** - Segmenta o texto em pedaços menores para melhor processamento
3. **Gera embeddings** - Converte o texto em vetores numéricos usando um modelo de embedding local
4. **Cria banco vetorial** - Armazena os embeddings no Chroma para busca semântica
5. **Responde perguntas** - Utiliza um LLM local para responder perguntas com base no conteúdo do documento

## Tecnologias Utilizadas

- **LangChain** - Framework para construção de aplicações com LLMs
- **Chroma** - Banco de dados vetorial para armazenamento de embeddings
- **Ollama** - Runtime para executar modelos de IA localmente
- **PyPDF** - Processamento de arquivos PDF

## Dependências

As dependências do projeto estão listadas em `requirements.txt`:

- `langchain-community` - Integração com ferramentas de terceiros
- `langchain-text-splitters` - Divisão de texto em chunks
- `langchain-ollama` - Integração com Ollama para embeddings e LLM
- `chromadb` - Banco de dados vetorial
- `pypdf` - Processamento de PDFs

## Pré-requisitos

- **Python** 3.10+
- **Ollama** instalado e executando (baixar em https://ollama.ai/)
- Modelos Ollama baixados:
  - `nomic-embed-text` (para embeddings)
  - `phi3:mini` (para LLM)

### Instalando modelos no Ollama

```bash
ollama pull nomic-embed-text
ollama pull phi3:mini
