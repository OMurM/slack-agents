from openai import OpenAI
from app.config import Config

# Inicializar cliente de OpenAI (apuntando a la API compatible de OpenRouter)
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=Config.OPENROUTER_API_KEY,
)

def generate_chat_response(messages: list) -> str:
    """
    Recibe una lista de diccionarios con el historial de mensajes:
    [
      {"role": "system", "content": "Eres un asistente..."},
      {"role": "user", "content": "Hola"},
      {"role": "assistant", "content": "¡Hola!"},
      ...
    ]
    Y devuelve la respuesta del modelo.
    """
    try:
        response = client.chat.completions.create(
            model=Config.OPENROUTER_MODEL,
            messages=messages,
            # Headers opcionales recomendados por OpenRouter
            extra_headers={
                "HTTP-Referer": "https://github.com/slack-agents",
                "X-Title": "Slack Agents Bot",
            }
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error llamando a OpenRouter: {e}")
        return "Lo siento, ha ocurrido un error al procesar tu mensaje con el LLM."
