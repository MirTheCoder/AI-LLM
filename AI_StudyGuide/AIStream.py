from dotenv import load_dotenv
from groq import BaseModel, Groq #Lets us talk to the Groq AI models
import os
from langchain_core.prompts import PromptTemplate #Lets us create prompts for the AI to respond to
from langchain_core.output_parsers import PydanticOutputParser #Lets us parse the output from the AI


load_dotenv() #Needed in order to load our .env file

groq_api_key = os.getenv("GROQ_API_KEY") # Load the API key from the .env file
client = Groq(api_key=groq_api_key) #This will use our API key to connect us to the Groq API

print("Chat bot is ready! Type your message and press Enter to chat. Type 'exit' to quit.")


#When the code is running, it will keep a chat stream going until the user types 'exit'
while True:
    user_input = input("You: ")
    #Break the loop if the user types 'exit', thus signaling the end of the chat session
    if user_input.lower() == 'exit': #Put it to .lower to prevent any case sensitivity issues
        print("Exiting chat. Goodbye!")
        break

    print("Chatbot: ", end="", flush=True) #Prints the chatbot's response on the same line as "Chatbot: "

    #Allows us to ask the API for a response based off of the users input
    stream = client.chat.completions.create(
        model="openai/gpt-oss-120b", #this specifies the model we want the user to be able to talk to
        
        #We have a system and user message. One that tells the AI how it should behave and the user role will allow us to pass the users inputs into the chatbot.
        messages=[
            {"role": "system", "content": "You are a helpful tutor that will help students with their studies and answer their questions."},
            {"role": "user", "content": user_input}
        ],
        stream=True #Enables the stream between the user and the API
        #This will also show us live responses from the API just like chatgpt does
    )

    #Because the AI gives its response piece by piece, this loop will take each chunk of the response and display it on the screen in real time
    for chunk in stream:
        #This will tell our code to pick the first new piece of content, we also are making sure to print only chunks that have actual content
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True) #Prints the response from the API in real time, also tells our code to stay on the same line and also immediatley display the test  
    print()


class ChatbotResponse(BaseModel):
    topic: str

    