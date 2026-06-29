import re
from slack_bolt import App
from app.config import Config
from app.llm import generate_chat_response

# Inicializar app de Slack
slack_app = App(token=Config.SLACK_BOT_TOKEN)

SYSTEM_PROMPT = {
    "role": "system", 
    "content": "Eres un asistente útil, amigable e inteligente integrado en Slack. Ayudas al usuario en todo lo que necesite. Recuerda el contexto de la conversación anterior."
}

def fetch_thread_history(client, channel_id, thread_ts, bot_user_id, limit=10):
    """
    Obtiene el historial de un hilo (thread) y extrae solo los últimos `limit` mensajes
    para no saturar la ventana de contexto del LLM.
    """
    try:
        # Por defecto trae hasta 100 mensajes. 
        result = client.conversations_replies(channel=channel_id, ts=thread_ts)
        messages = result.get("messages", [])
        
        # Nos quedamos solo con los últimos N mensajes del hilo
        messages = messages[-limit:]
        
        formatted_messages = [SYSTEM_PROMPT]
        
        for msg in messages:
            text = msg.get("text", "")
            # Limpiar menciones al bot para no ensuciar el prompt
            clean_text = re.sub(f'<@{bot_user_id}>', '', text).strip()
            
            if not clean_text:
                continue
                
            # Si el mensaje lo envió el bot, el rol es "assistant", si no "user"
            role = "assistant" if msg.get("bot_id") or msg.get("user") == bot_user_id else "user"
            formatted_messages.append({"role": role, "content": clean_text})
            
        return formatted_messages
    except Exception as e:
        print(f"Error fetching thread history: {e}")
        return []

def fetch_im_history(client, channel_id, bot_user_id, limit=10):
    """
    Obtiene los últimos N mensajes de un chat directo y los formatea.
    """
    try:
        # Limitamos la petición a Slack para no traer mensajes innecesarios
        result = client.conversations_history(channel=channel_id, limit=limit)
        messages = result.get("messages", [])
        
        # Slack devuelve los mensajes del más reciente al más antiguo.
        # Necesitamos invertirlos para el LLM (del más antiguo al más reciente).
        messages.reverse()
        
        formatted_messages = [SYSTEM_PROMPT]
        
        for msg in messages:
            text = msg.get("text", "")
            if not text:
                continue
                
            role = "assistant" if msg.get("bot_id") or msg.get("user") == bot_user_id else "user"
            formatted_messages.append({"role": role, "content": text})
            
        return formatted_messages
    except Exception as e:
        print(f"Error fetching IM history: {e}")
        return []

@slack_app.event("app_mention")
def handle_app_mention_events(body, say, client):
    """Maneja las menciones a la app en canales de Slack."""
    event = body.get("event", {})
    channel_id = event.get("channel")
    # Si ya está en un hilo, usa thread_ts, si no, usa ts del mensaje original
    thread_ts = event.get("thread_ts", event.get("ts")) 
    
    bot_user_id = body.get("authorizations", [{}])[0].get("user_id", "")
    
    # Extraemos el historial completo del hilo
    messages_context = fetch_thread_history(client, channel_id, thread_ts, bot_user_id)
    
    if not messages_context:
        # Fallback de seguridad por si falla la API
        clean_text = re.sub(f'<@{bot_user_id}>', '', event.get("text", "")).strip()
        messages_context = [SYSTEM_PROMPT, {"role": "user", "content": clean_text}]
        
    print(f"[Mención] Procesando con {len(messages_context)-1} mensajes de contexto.")
    
    response_text = generate_chat_response(messages_context)
    
    say(text=response_text, thread_ts=thread_ts)

@slack_app.message(".*")
def handle_direct_messages(message, say, client, body):
    """Maneja los mensajes directos (DM) a la app con historial."""
    # Evitar responder a mensajes de otros bots o de sí mismo
    if message.get("bot_id") or message.get("subtype") == "bot_message":
        return
    
    # Responder solo en canales DMs (Direct Messages)
    if message.get("channel_type") == "im":
        channel_id = message.get("channel")
        bot_user_id = body.get("authorizations", [{}])[0].get("user_id", "")
        
        # Extraemos los últimos mensajes de este canal directo
        messages_context = fetch_im_history(client, channel_id, bot_user_id)
        
        if not messages_context:
            # Fallback de seguridad
            text = message.get("text", "")
            messages_context = [SYSTEM_PROMPT, {"role": "user", "content": text}]
            
        print(f"[Mensaje Directo] Procesando con {len(messages_context)-1} mensajes de contexto.")
            
        response_text = generate_chat_response(messages_context)
        say(text=response_text)
