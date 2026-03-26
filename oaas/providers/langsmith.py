import os
from langsmith import Client

def init_langsmith(config):
    os.environ["LANGCHAIN_API_KEY"] = config.get("api_key")
    os.environ["LANGCHAIN_TRACING_V2"] = "true"

    client = Client()
    print("[OAAS] LangSmith initialized")
    return client