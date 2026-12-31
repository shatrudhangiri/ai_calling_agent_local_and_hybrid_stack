from typing import Literal
from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
    voice_mode: Literal["local","hybrid"]="local"

    livekit_url: str= "ws://localhost:7880"
    livekit_api_key: str ="devkey"
    livekit_api_secret: str = "secret"

    redis_url: str="redis://localhost:6379"
    qdrant_url: str = "http://localhost:6333"

    ##local settings

    ollama_base_url:str ="http://localhost:11434/v1"
    ollama_model:str ="qwen2.5:3b"
    local_whisper_model:str = "base"
    local_tts_url: str = "http://localhost:8880/v1"


    #Hybrid settings
    deepgram_api_key:str ="" 
    groq_api_key: str =""
    cartesia_api_key:str =""

    model_config= SettingsConfigDict(env_file=".env", extra="ignore")

settings= Settings()
