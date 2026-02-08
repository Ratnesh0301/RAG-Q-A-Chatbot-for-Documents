from pydantic import BaseSettings, Field
from functools import lru_cache

class Setings(BaseSettings):
    #LLM/Embeddings
    OPENAI_API_KEY: str = Field(...,env="OPENAI_API_KEY")
    OPENAI_MODEL: str = "gpt-4o-mini"
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-large"

    #Paths
    BASE_DIR: str = "."
    DOCS_DIR: str = "data/source/docs"
    VECTOR_STORE_DIR: str = "data/vector_store"

    #RAG Parameters
    CHUNK_SIZE: int = 800
    CHUNK_OVERLAP: int = 200
    TOP_K: int = 5

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Setings:
    return Setings
