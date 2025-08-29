from openai import AzureOpenAI
from azure.core.credentials import AzureKeyCredential

api_key = "2Sh5ey1jEB74u403YhaiM9KktNpDFtdeIH61qxZ85kBEjEzBJdNzJQQJ99BEACYeBjFXJ3w3AAABACOGfCVn"
endpoint = "https://theyta-ai.openai.azure.com/"

client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint=endpoint,
    credential=AzureKeyCredential(api_key)
)

