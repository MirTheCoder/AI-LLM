from dotenv import load_dotenv
from google import genai
import os



load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")
print("Our key: ", gemini_api_key)
client = genai.Client(api_key=gemini_api_key)  # This will use our API key to connect to the Gemini API

#Creates a chat that will also keep track of the conversation history
chat = client.chats.create(model="gemini-3.8-flash")  # This will create a chat session with the Gemini model


while True:
    message = input("You: ")
    if message.lower() == "quit":
        break

    res = chat.send_message(message)
    print("Jarvis: ", res.text)