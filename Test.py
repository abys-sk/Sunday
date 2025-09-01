from google import genai
import os
from dotenv import load_dotenv
import json

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def get_realtime_models():
    realtime_models = []
    for model in client.models.list():
        details = json.loads(model.model_dump_json())
        
        # In new SDK, generation methods are under capabilities
        caps = details.get("capabilities", {})
        if caps.get("bidiGenerateContent") or caps.get("realtime"):
            realtime_models.append(model.name)
    
    return realtime_models

if __name__ == "__main__":
    models = get_realtime_models()
    if models:
        print("💖 Realtime-supported models found:")
        for m in models:
            print("  -", m)
    else:
        print("🥺 No realtime-supported models found.")
