import os
from flask import Flask, request
from twilio.rest import Client
from twilio.twiml.messaging_response import MessagingResponse
import openai
from dotenv import load_dotenv
import logging

load_dotenv()

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

# Configuración
TWILIO_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_PHONE = os.getenv('TWILIO_PHONE_NUMBER')
OPENROUTER_KEY = os.getenv('OPENROUTER_API_KEY')
OPENROUTER_MODEL = os.getenv('OPENROUTER_MODEL', 'nvidia/llama-3.1-nemotron-70b-instruct:free')

twilio_client = Client(TWILIO_SID, TWILIO_TOKEN)

def get_ai_response(user_message):
    """Obtiene respuesta de OpenRouter (Nvidia model)"""
    try:
        response = openai.ChatCompletion.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "system", "content": "Eres un asistente amable y útil. Responde de forma concisa."},
                {"role": "user", "content": user_message}
            ],
            api_base="https://openrouter.ai/api/v1",
            api_key=OPENROUTER_KEY,
            max_tokens=150
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        logging.error(f"Error con OpenRouter: {e}")
        return "Lo siento, no puedo responder ahora."

@app.route('/whatsapp', methods=['POST'])
def whatsapp_webhook():
    """Webhook para Twilio WhatsApp"""
    incoming_msg = request.values.get('Body', '').strip()
    sender = request.values.get('From', '')
    
    logging.info(f"Mensaje de {sender}: {incoming_msg}")
    
    if incoming_msg.lower() in ['hola', 'hi', 'hello']:
        reply = "¡Hola! Soy un bot automatizado. ¿En qué puedo ayudarte?"
    else:
        reply = get_ai_response(incoming_msg)
    
    resp = MessagingResponse()
    resp.message(reply)
    return str(resp)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
