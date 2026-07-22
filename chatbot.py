import requests
import json

class VCETChatbot:
    """VCET Chatbot - Auto-detects working Groq models"""
    
    def __init__(self, api_key: str, knowledge_base_path: str = "knowledge_base.txt"):
        """Initialize chatbot with Groq API"""
        self.api_key = api_key
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.knowledge_base = self._load_knowledge_base(knowledge_base_path)
        
        # List of models to try (newest first)
        self.models = [
            "llama-3.2-90b-vision-preview",
            "llama-3.2-11b-vision-preview",
            "llama-3.2-90b-text-preview",
            "llama-3.2-1b-preview",
            "llama-3.1-405b-reasoning",
            "llama-3.1-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768",
            "gemma2-9b-it",
            "gemma-7b-it"
        ]
        
        print("✅ VCET Chatbot initialized!")
        
    def _load_knowledge_base(self, path: str) -> str:
        """Load knowledge base from file"""
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
                print(f"✅ Knowledge base loaded!")
                return content
        except FileNotFoundError:
            print(f"❌ Error: {path} not found!")
            return "No knowledge base available."
        except Exception as e:
            print(f"❌ Error: {e}")
            return "Error loading knowledge base."
    
    def create_prompt(self, user_question: str) -> str:
        """Create prompt"""
        prompt = f"""You are a VCET Puttur college chatbot.

KNOWLEDGE BASE:
{self.knowledge_base}

Answer based ONLY on knowledge base above.
If not available, say: "I don't have that info. Call 08251-236775"

QUESTION: {user_question}

ANSWER:"""
        
        return prompt
    
    def get_response(self, user_question: str) -> str:
        """Get response - tries models until one works"""
        try:
            prompt = self.create_prompt(user_question)
            
            headers = {
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            }
            
            # Try each model until one works
            for model in self.models:
                try:
                    print(f"🔄 Trying model: {model}...")
                    
                    request_body = {
                        "model": model,
                        "messages": [
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        "temperature": 0.3,
                        "max_tokens": 1000
                    }
                    
                    response = requests.post(
                        self.api_url,
                        headers=headers,
                        json=request_body,
                        timeout=30
                    )
                    
                    print(f"📊 {model} - Status: {response.status_code}")
                    
                    # Success!
                    if response.status_code == 200:
                        result = response.json()
                        answer = result['choices'][0]['message']['content']
                        print(f"✅ SUCCESS with {model}!")
                        return answer
                    
                    # Model not available, try next
                    elif response.status_code == 400 or response.status_code == 404:
                        print(f"❌ {model} not available, trying next...")
                        continue
                    
                    # API key issue
                    elif response.status_code == 401:
                        return "❌ Invalid API Key\n\nGet new key at: https://console.groq.com/keys"
                    
                    # Rate limit - try next model
                    elif response.status_code == 429:
                        print(f"⏳ {model} rate limited, trying next...")
                        continue
                    
                    else:
                        print(f"❌ {model} error {response.status_code}, trying next...")
                        continue
                        
                except requests.exceptions.Timeout:
                    print(f"⏱️ {model} timeout, trying next...")
                    continue
                except Exception as e:
                    print(f"❌ {model} exception: {str(e)}, trying next...")
                    continue
            
            # If we get here, all models failed
            return """❌ All Groq models failed

Possible reasons:
1. Invalid API Key
2. Account issues
3. Groq API down

Solutions:
• Check API key at: https://console.groq.com/keys
• Create fresh API key
• Try again in 5 minutes

Contact: 08251-236775"""
                
        except Exception as e:
            return f"❌ Error: {str(e)}\n\nCall: 08251-236775"
    
    def chat(self, question: str) -> dict:
        """Main chat function"""
        if not question.strip():
            return {
                "question": question,
                "answer": "Please ask a question."
            }
        
        answer = self.get_response(question)
        
        return {
            "question": question,
            "answer": answer
        }