import os
import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
from dotenv import load_dotenv
import openai
import logging

load_dotenv()
logging.basicConfig(level=logging.INFO)

class SmartScraper:
    def __init__(self):
        self.openai_client = openai.OpenAI(
            api_key=os.getenv('OPENROUTER_API_KEY'),
            base_url="https://openrouter.ai/api/v1"
        )
        self.model = os.getenv('OPENROUTER_MODEL', 'nvidia/llama-3.1-nemotron-70b-instruct:free')
    
    def scrape_url(self, url):
        """Extrae texto de una URL"""
        try:
            headers = {'User-Agent': 'Mozilla/5.0'}
            resp = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(resp.content, 'html.parser')
            
            # Remover scripts/styles
            for script in soup(["script", "style"]):
                script.decompose()
            
            text = soup.get_text(separator='\n')
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            return '\n'.join(lines[:5000])  # Limitar tamaño
        except Exception as e:
            logging.error(f"Error scraping {url}: {e}")
            return None
    
    def analyze_with_ai(self, content, instructions):
        """Analiza contenido con IA"""
        try:
            response = self.openai_client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": instructions},
                    {"role": "user", "content": content[:4000]}
                ],
                max_tokens=1000
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            logging.error(f"Error IA: {e}")
            return None
    
    def run(self, config_file='scrape_config.json'):
        """Ejecuta scraping basado en config JSON"""
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        results = []
        for task in config.get('tasks', []):
            url = task['url']
            instructions = task.get('instructions', 'Extract key information, prices, dates, contact info.')
            
            logging.info(f"Scraping: {url}")
            content = self.scrape_url(url)
            
            if content:
                analysis = self.analyze_with_ai(content, instructions)
                results.append({
                    'url': url,
                    'timestamp': datetime.now().isoformat(),
                    'extracted_content': content[:500],
                    'ai_analysis': analysis
                })
        
        # Guardar resultados
        output_file = f"scrape_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        logging.info(f"Resultados guardados en {output_file}")
        return output_file

if __name__ == '__main__':
    scraper = SmartScraper()
    scraper.run()
