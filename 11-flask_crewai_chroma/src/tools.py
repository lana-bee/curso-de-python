import os
import shutil # Para manipulação de arquivos e diretórios
from pypdf import PdfReader # Para ler pdf
from langchain_text_splitters import RecursiveCharacterTextSplitter # Para dividir os textos em chunks
from langchain_chroma import Chroma
from src.config import azure_embeddings # importando um objeto do arquivo src.config
from langchain_core.tools import tool

PASTA_PDFS = "pdfs"
DIRETORIO_DB = "chroma_db"

def processar_pdfs():
    os.makedirs(PASTA_PDFS, exist_ok=True)

    if os.path.exists(DIRETORIO_DB):
        try:
            shutil.rmtree(DIRETORIO_DB)
            print(f"Banco antigo em {DIRETORIO_DB} resetado para re-indexação.")
        except Exception as erro:
            print(f"Aviso ao limpar diretório: {erro}")

    
    # Buscar todos os pdfs na pasta PDFS 
    arquivos_pdf = [os.path.join(PASTA_PDFS, f) for f in os.listdir(PASTA_PDFS) if f.lower().endswith('.pdf')]

    if not arquivos_pdf:
        print(f"Nenhum arquivo de pdf restou na pasta. 0 banco vetorial está limpo.") 
        return None
    

    textos_páginas = []
    metadados = []

    for caminho_pdf in arquivos_pdf:
        nome_arquivo = os.path.basename(caminho_pdf)
        print(f"Processando {nome_arquivo}...")
        leitor = PdfReader(caminho_pdf)
        for pagina in leitor.pages:
            texto_pagina = pagina.extract_text()
            if texto_pagina:
                textos_páginas.append(texto_pagina)
                metadados.append({"arquivo": nome_arquivo})

    if not textos_páginas:
        print("Nenhum texto válido foi extraído dos PDFs.")
        return None

    # Fatiamento do texto em chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000, # Vai determinar o tamanho de cada fatia
        chunk_owerlap=200, # Vai cortar determinadas caracteres e voltar um determinado número para trás
        length_function=len # Vai contar o tamanho
    )
    docs = text_splitter.create_documents(textos_páginas, metadatas=metadados)
    print(f"Total de {len(docs)} chunks gerados.")

    #Gerando novos embeddings e salvando no banco vetorial
    print("Gerando novos embeddings no chromaDB...")
    vectorestore = Chroma.from_documents(
        documents=docs,
        embedding=azure_embeddings,
        persist_directory=DIRETORIO_DB
    )
    print("Banco vetorial sincronizado com sucesso.")
    return vectorestore

@tool("Consultar Base de Conhecimento PDF")
def consultar_base_conhecimento(query: str) -> str:
    """Útil para consultar informações presentes nos documentos PDF cadastrados."""
    if not os.path.exists(DIRETORIO_DB):
        return "Nenhum documento cadastrado na base de conhecimento no momento."

    vectorstore = Chroma(
        persist_directory=DIRETORIO_DB,
        embedding_function=azure_embeddings
    )

    resultados = vectorstore.similarity_search(query, k=3)

    if not resultados:
        return "Nenhuma informação relevante foi encontrada na base de conhecimento."

    return "\n\n---\n\n".join([doc.page_content for doc in resultados])


if __name__ == "__main__":
    processar_pdfs()