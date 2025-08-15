from openai import AzureOpenAI
from azure.core.credentials import AzureKeyCredential

api_key = "2Sh5ey1jEB74u403YhaiM9KktNpDFtdeIH61qxZ85kBEjEzBJdNzJQQJ99BEACYeBjFXJ3w3AAABACOGfCVn"


client = AzureOpenAI(api_version="2024-12-01-preview",
azure_endpoint="https://wikik-me6pjdb3-eastus2.cognitiveservices.azure.com/",
api_key=api_key)

endpoint = "https://theyta-ai.openai.azure.com/"
model_name = "text-embedding-3-small"
deployment = "text-embedding-3-small"
api_version = "2024-02-01"
client = AzureOpenAI(api_version="2024-12-01-preview", 
azure_endpoint=endpoint, 
api_key=api_key)

