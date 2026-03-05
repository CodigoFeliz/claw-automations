# DocuMind AI

Procesador de PDFs con IA. Extrae, resume y analiza documentos automáticamente.

## 📁 Estructura
```
docs-ai-processor/
├── pdfs/              # Pon aquí tus PDFs
├── docs_ai_processor.py
├── requirements.txt
└── .env
```

## 🚀 Setup

1. Instala:
```bash
pip install -r requirements.txt
```

2. Configura tu `.env` con OpenRouter API key

3. Coloca tus PDFs en la carpeta `pdfs/`

4. Corre:
```bash
python docs_ai_processor.py
```

5. Resultados en `docu_results_YYYYMMDD_HHMMSS.json`

## 🎯 Personaliza las instrucciones
Edita la variable `instructions` en el script para cambiar qué extrae la IA:
- "Extrae solo nombres y teléfonos"
- "Busca montos en dólares"
- "Clasifica por tipo de documento"

## 📊 Output:
```json
{
  "filename": "factura.pdf",
  "timestamp": "2025-03-05T20:00:00",
  "text_preview": "Factura #123...",
  "ai_analysis": "Resumen: ...\nPuntos clave:\n- ...\n..."
}
```

## 💡 Casos de uso
- Procesar facturas automáticamente
- Analizar contratos
- Extraer datos de reports
- Resumir documentos largos
