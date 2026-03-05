# Smart Scraper with AI

Scraping automático + análisis con IA (Nvidia/OpenRouter).

## 🎯 Uso

1. Instala:
```bash
pip install -r requirements.txt
```

2. Configura `.env` con tu OpenRouter API key

3. Edita `scrape_config.json` con las URLs y lo que quieres extraer

4. Ejecuta:
```bash
python smart_scraper.py
```

5. Resultados en `scrape_results_YYYYMMDD_HHMMSS.json`

## 📊 Ejemplo de output:
```json
[
  {
    "url": "https://tienda.com/producto",
    "timestamp": "2025-03-05T20:00:00",
    "extracted_content": "Nombre: Laptop XYZ...",
    "ai_analysis": "Precio: $999. En stock. Oferta: 10% off."
  }
]
```

## 🔧 Configuración flexible
Cambia `instructions` en el JSON para decirle a la IA qué extraer.
