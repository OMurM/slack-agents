# Slack Agents

Un proyecto experimental para integrar Agentes de Inteligencia Artificial directamente en Slack utilizando **OpenRouter** como proveedor de LLM. Este proyecto está diseñado para ser escalable, comenzando con un agente conversacional simple y evolucionando hacia un sistema multi-agente donde los agentes puedan colaborar y delegar tareas en subagentes.

## Características Principales

*   **Integración con Slack:** Interfaz principal de comunicación, manteniendo el histórico y el contexto de las conversaciones directamente en los hilos (threads) de Slack.
*   **OpenRouter:** Acceso flexible a múltiples modelos de lenguaje (como Claude, GPT-4, Llama, etc.) a través de una única API.
*   **Diseño Modular:** Arquitectura pensada para facilitar la escalabilidad hacia sistemas multi-agente.
*   **Open Source Ready:** Diseñado para ser fácilmente desplegable y configurable por otros usuarios.

## Roadmap del Proyecto

### Fase 1: El MVP (Conexión Base)
- [ ] Configurar aplicación de Slack (Socket Mode).
- [ ] Crear estructura base del proyecto.
- [ ] Integrar proveedor LLM (OpenRouter).
- [ ] Lograr que el bot responda menciones y mensajes directos.

### Fase 2: Contexto y Memoria
- [ ] Implementar la capacidad de leer el historial de los hilos (threads) de Slack para dar contexto continuo al agente.

### Fase 3: Ecosistema Multi-Agente
- [ ] Introducir un agente Orquestador.
- [ ] Crear subagentes con tareas específicas.
- [ ] Permitir la comunicación y paso de tareas entre agentes antes de entregar la respuesta final al usuario.

## Requisitos Previos

Para ejecutar este proyecto, necesitarás:

1.  **Credenciales de Slack:**
    *   `SLACK_BOT_TOKEN` (xoxb-...)
    *   `SLACK_APP_TOKEN` (xapp-...)
2.  **Credenciales de OpenRouter:**
    *   `OPENROUTER_API_KEY`
3.  **Entorno de Ejecución:**
    *   *(Por definir, propuesto: Python 3.10+)*

## Empezando

*Instrucciones de configuración paso a paso próximamente...*
