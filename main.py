from slack_bolt.adapter.socket_mode import SocketModeHandler
from app.config import Config
from app.slack_events import slack_app

if __name__ == "__main__":
    try:
        # Validar que todas las variables de entorno estén presentes
        Config.validate()
    except ValueError as e:
        print(f"ERROR: {e}")
        print("Asegúrate de configurar las variables en tu archivo .env")
        exit(1)
        
    print("Iniciando Slack Agent Bot en Socket Mode (Fase 2: Modular + Memoria)...")
    print(f"Usando modelo: {Config.OPENROUTER_MODEL}")
    
    # Iniciar la aplicación
    handler = SocketModeHandler(slack_app, Config.SLACK_APP_TOKEN)
    handler.start()
