import os
from dotenv import load_dotenv
from crewai import LLM
from langchain_openai import AzureOpenAIEmbeddings # faz a conexão com a nuvem da azure

load_dotenv() # Carrega as variáveis de ambiente do arquivo .env

# Configura o modelo de LLM da Azure para o uso com CrewAI
azure_llm = LLM(
    model=f"azure/{os.getenv('AZURE_OPENAI_CHAT_DEPLOYMENT_NAME')}",
    api_key=os.getenv('AZURE_OPENAI_API_KEY'),
    base_url=os.getenv('AZURE_OPENAI_ENDPOINT'),
    api_version=os.getenv('AZURE_OPENAI_API_VERSION')
)

# Configura o modelo de Embeddings da Azure OpenAI Para o uso com o crewAI
azure_embeddings = AzureOpenAIEmbeddings(
    azure_deployment=os.getenv('AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT_NAME'),
    azure_endpoint=os.getenv('AZURE_OPENAI_ENDPOINT'),
    api_key=os.getenv('AZURE_OPENAI_API_KEY'),
    api_version=os.getenv('AZURE_OPENAI_API_VERSION')
)

print("Conexão com Azure OpenAI configurada com sucesso!")