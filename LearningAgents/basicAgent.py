import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

print("OpenRouter URL:", os.getenv("openrouter_url", "Not set"))

class BasicAgent:
    def __init__(self,use_openrouter=False):
        if use_openrouter:
            #OpenRouter setup
            self.client = OpenAI(
                base_url=os.getenv("openrouter_url", ""),
                api_key=os.getenv("api_key", "")
            )
            self.model= os.getenv("api_model","")
        else:
            #Ollama setup (local)
            self.client = OpenAI(
                base_url=os.getenv("ollama_url",""),  # Ollama API v1 endpoint
                api_key="ollama"  # Ollama doesn't need real API key
            )
            self.model = "qwen2.5:1.5b"

    def run(self, user_input):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": user_input}]
        )
        return response.choices[0].message.content
    
# Usage
# For OpenRouter    
# agent = BasicAgent(use_openrouter=True) 
# For Ollama (make sure Ollama is running locally)
agent = BasicAgent(use_openrouter=False)  
result = agent.run("Tell me a joke")
print(result)
        