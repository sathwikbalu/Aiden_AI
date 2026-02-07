import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

print("Loading .env...")
try:
    load_dotenv()
    print(".env loaded.")
except Exception as e:
    print(f"Error loading .env: {e}")

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("ERROR: GOOGLE_API_KEY not found in environment.")
else:
    print(f"GOOGLE_API_KEY found: {api_key[:5]}...{api_key[-5:]}")
    
    models_to_try = ["gemini-2.5-flash", "gemini-pro", "gemini-2.0-pro"]
    for model_name in models_to_try:
        print(f"Testing model: {model_name}...")
        try:
            llm = ChatGoogleGenerativeAI(model=model_name, temperature=0)
            response = llm.invoke("Hello")
            print(f"Success with {model_name}!")
            print(response.content)
            break
        except Exception as e:
            print(f"Failed with {model_name}: {e}")
