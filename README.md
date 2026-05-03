# RAG Local - Retrieval-Augmented Generation

Um projeto de **Retrieval-Augmented Generation (RAG)** que funciona completamente offline, permitindo fazer perguntas sobre documentos PDF utilizando modelos de IA locais.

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

```
langchain-community==0.4.1
langchain-text-splitters==1.1.2
chromadb==1.5.8
pypdf==6.10.2
langchain-ollama==1.1.0
```

## Pré-requisitos

- **Python** 3.10+
- **Ollama** instalado e executando (https://ollama.ai/)
- Modelos Ollama baixados:
  - `nomic-embed-text` (para embeddings)
  - `phi3:mini` (para LLM)

### Instalando modelos no Ollama

```bash
ollama pull nomic-embed-text
ollama pull phi3:mini
```

## Instalação

1. Clone o repositório:
```bash
git clone <repo-url>
cd "RAG local"
```

2. Crie e ative o ambiente virtual:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Certifique-se de que o Ollama está em execução:
```bash
ollama serve
```

## Como usar

1. Place seu arquivo PDF na pasta do projeto e renomeie para `documento.pdf` (ou atualize o nome em `app.py`)

2. Execute o aplicativo:
```bash
python app.py
```

3. O programa irá:
   - Carregar o documento PDF
   - Criar o banco vetorial
   - Executar a pergunta definida no código
   - Exibir a resposta no terminal

## Customização

Para fazer outras perguntas, edite a variável `query` em `app.py`:

```python
query = "Sua pergunta aqui"
```

## Limitações

- O banco vetorial é recriado a cada execução (sem persistência)
- Desempenho depende do hardware disponível
- Modelos locais têm capacidade limitada comparado a APIs externas

## Licença

MIT