from openai import OpenAI
from dotenv import load_dotenv
import os

# ============================================================
# Load Environment Variables
# ============================================================

load_dotenv()

# ============================================================
# Read OpenAI API Key
# ============================================================

api_key=os.getenv("OPEN_API_KEY")

print(api_key)

# ============================================================
# Create OpenAI Client
# ============================================================

client = OpenAI(api_key=api_key)

# ============================================================
# Function to Call GPT Model
# ============================================================

def ask_gpt(model,prompt):
    print(prompt)
    response=client.responses.create(model=model, input=prompt)
    print(response)
    return response.output_text
