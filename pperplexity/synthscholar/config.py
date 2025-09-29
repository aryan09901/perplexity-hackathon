import os
from dotenv import load_dotenv


load_dotenv()

class Config:
    # API Keys
    PERPLEXITY_API_KEY = os.getenv('PERPLEXITY_API_KEY')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    
    # App Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Model Configuration
    PERPLEXITY_MODEL = "sonar-medium-online"
    OPENAI_MODEL = "gpt-4"
    
    # Audio Configuration
    AUDIO_SPEECH_RATE = 1.0
    AUDIO_VOLUME = 1.0
    