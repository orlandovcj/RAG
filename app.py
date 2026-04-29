from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama

# 1. Carregar documento
loader = PyPDFLoader("documento.pdf")
docs = loader.load()

# 2. Dividir em chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_documents(docs)

# 3. Gerar embeddings (local)
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 4. Criar banco vetorial
db = Chroma.from_documents(chunks, embeddings)

# 5. Criar LLM
llm = Ollama(model="mistral")  # ou gemma4:e4b

# 6. Pergunta + recuperação
query = "Qual é o tema principal do documento?"
docs = db.similarity_search(query, k=3)

context = "\n".join([d.page_content for d in docs])

prompt = f"""
Use o contexto abaixo para responder:

{context}

Pergunta: {query}
"""

resposta = llm.invoke(prompt)

print(resposta)