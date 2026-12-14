import json

import requests

# # Configurações do Ollama
# OLLAMA_URL = "http://localhost:3001"
# # OLLAMA_MODEL = "phi3:mini"  # Altere para o modelo baixado no seu Ollama

class OllamaDriver:
    def __init__(self, base_url = "http://localhost:3001"):
        self.base_url = base_url
        self.endpoint = f"{self.base_url}/generate"

    def send_prompt(self, prompt):
        """
        Envia o histórico de mensagens à LLM hospedada no Ollama usando Requests
        e retorna o texto da resposta.
        """
        # Corpo da requisição: modelo, histórico e resposta completa (sem streaming)
        payload = {
            "user_prompt": prompt,
        }

        # Chamada HTTP POST ao endpoint de chat do Ollama
        try:
            response = requests.post(
                self.endpoint, 
                json=payload,
                headers={"Content-Type": "application/json"},
            )
            response.raise_for_status()

            # Extrai o conteúdo da resposta do modelo
            result = response.json()
            return result.get("response", 'Erro ao obter resposta')
        
        except requests.RequestException as e:
            return f"Erro ao comunicar com o Ollama: {str(e)}"
        except json.JSONDecodeError:
            return "Erro ao decodificar a resposta do Ollama."