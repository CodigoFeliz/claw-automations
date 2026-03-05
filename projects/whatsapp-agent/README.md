# WhatsApp Agent

Bot de WhatsApp que responde automáticamente usando IA (Nvidia/OpenRouter).

## 🚀 Setup (5 minutos)

1. Instala dependencias:
```bash
pip install -r requirements.txt
```

2. Consigue tus API keys:
- [Twilio](https://www.twilio.com/console) (trial gratis $15)
- [OpenRouter](https://openrouter.ai/) (gratis, modelos Nvidia free tier)

3. Copia `.env.example` a `.env` y llena tus keys

4. Corre el bot:
```bash
python whatsapp_agent.py
```

5. Configura webhook en Twilio:
   - Ve a Twilio Console → WhatsApp → Sandbox
   - Set Webhook URL a: `https://tu-domain.com/whatsapp` (usa ngrok para localhost)
   - O usa: `ngrok http 5000`

## 📱 Probar
Envía "hola" a tu número de Twilio sandbox y verás la respuesta IA.

## 🔐 Seguridad
Nunca subas tu `.env` a Git. Ya está en `.gitignore`.
