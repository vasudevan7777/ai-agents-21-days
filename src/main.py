import os
from dotenv import load_dotenv
from google import genai 

# Load environment variables
load_dotenv()

# Retrieve API Key
api_key = os.getenv("GEMINI_API_KEY")

# Validate API Key
if not api_key:
    raise ValueError("Gemini API key not found")

# Initialize Gemini Client
client = genai.Client(api_key = api_key)

# Send prompt to Gemini
response = client.models.generate_content(
    model = "gemini-3.8-flash",
    contents = "Explain what an AI Agent is in simple words."
)

# Display the response
print(response.text)