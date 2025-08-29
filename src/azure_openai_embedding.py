from openai import AzureOpenAI

api_key = "2Sh5ey1jEB74u403YhaiM9KktNpDFtdeIH61qxZ85kBEjEzBJdNzJQQJ99BEACYeBjFXJ3w3AAABACOGfCVn"
endpoint = "https://theyta-ai.openai.azure.com/"

client = AzureOpenAI(
    api_key=api_key,
    azure_endpoint=endpoint,
    api_version="2024-12-01-preview"
)

def generate_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",  # your deployment name
        input=text
    )
    return response.data[0].embedding

def generate_batch_embeddings(texts):
    """
    texts: list of strings
    Returns list of embedding vectors.
    """
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )
    return [item.embedding for item in response.data]

if __name__ == "__main__":
    texts = [
        "Testing embedding generation with Azure OpenAI.",
        "Use 'model' parameter to specify deployment."
    ]
    batch_embeddings = generate_batch_embeddings(texts)
    for i, emb in enumerate(batch_embeddings, 1):
        print(f"Text {i} embedding length: {len(emb)}")

