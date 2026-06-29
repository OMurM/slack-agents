import os
from dotenv import load_dotenv

# Forzamos la carga del .env para evitar problemas de caché en terminales locales
load_dotenv(override=True)

class Config:
    SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN")
    SLACK_APP_TOKEN = os.environ.get("SLACK_APP_TOKEN")
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
    OPENROUTER_MODEL = os.environ.get("OPENROUTER_MODEL", "openai/gpt-3.5-turbo")

    @classmethod
    def validate(cls):
        missing = []
        if not cls.SLACK_BOT_TOKEN: missing.append("SLACK_BOT_TOKEN")
        if not cls.SLACK_APP_TOKEN: missing.append("SLACK_APP_TOKEN")
        if not cls.OPENROUTER_API_KEY: missing.append("OPENROUTER_API_KEY")
        
        if missing:
            raise ValueError(f"Faltan variables de entorno obligatorias: {', '.join(missing)}")
