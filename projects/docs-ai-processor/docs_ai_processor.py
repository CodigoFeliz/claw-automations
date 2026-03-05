import os
import PyPDF2
from io import BytesIO
import openai
from dotenv import load_dotenv
import json
from datetime import datetime
import logging
from pathlib import Path

load_dotenv()
logging.basicConfig(level=logging.INFO)

class DocuMindAI:
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=os.getenv('OPENROUTER_API_KEY'),
            base_url="https://openrouter.ai/api/v1"
        )
        self.model = os.getenv('OPENROUTER_MODEL', 'nvidia/llama-3.1-nemotron-70b-instruct:free')
    
    def extract_text_from_pdf(self, pdf_path):
        """Extrae texto de PDF"""
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages[:10]:  # Limitar a 10 páginas
                    text += page.extract_text() + "\n"
                return text[:8000]  # Limitar tamaño para API
        except Exception as e:
            logging.error(f"Error leyendo PDF {pdf_path}: {e}")
            return None
    
    def process_text(self, text, instructions):
        """Procesa texto con IA"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": instructions},
                    {"role": "user", "content": text}
                ],
                max_tokens=1500
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            logging.error(f"Error procesando con IA: {e}")
            return None
    
    def process_folder(self, folder_path, instructions):
        """Procesa todos los PDFs en una carpeta"""
        folder = Path(folder_path)
        results = []
        
        for pdf_file in folder.glob("*.pdf"):
            logging.info(f"Procesando: {pdf_file.name}")
            text = self.extract_text_from_pdf(pdf_file)
            
            if text:
                analysis = self.process_text(text, instructions)
                results.append({
                    'filename': pdf_file.name,
                    'timestamp': datetime.now().isoformat(),
                    'text_preview': text[:500],
                    'ai_analysis': analysis
                })
        
        # Guardar resultados
        output_file = f"docu_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        logging.info(f"Resultados guardados en {output_file}")
        return output_file

if __name__ == '__main__':
    processor = DocuMindAI()
    
    # Configuración por defecto
    instructions = """
    Analiza este documento y genera:
    1. Resumen ejecutivo (2-3 párrafos)
    2. Puntos clave (bullet points)
    3. Personas/organizaciones mencionadas
    4. Fechas importantes
    5. Montos/cifras relevantes
    """
    
    results_file = processor.process_folder('./pdfs', instructions)
    print(f"✅ Procesamiento completo: {results_file}")
