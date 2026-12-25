from dotenv import load_dotenv
from groq import BaseModel, Groq #Lets us talk to the Groq AI models
import os
import groq
from langchain_core.prompts import PromptTemplate #Lets us create prompts for the AI to respond to
from langchain_core.output_parsers import PydanticOutputParser #Lets us parse the output from the AI


load_dotenv() #Needed in order to load our .env file

groq_api_key = os.getenv("GROQ_API_KEY") # Load the API key from the .env file
client = Groq(api_key=groq_api_key) #This will use our API key to connect us to the Groq API

print("Chat bot is ready! Type your message and press Enter to chat. Type 'exit' to quit.")


#When the code is running, it will keep a chat stream going until the user types 'exit'


#We are creating a function that will allow users to send requests to our groq API in order for it to teach them.
def chat_with_teacher(prompt, role="You are a helpful tutor that will help students with their studies and answer their questions."):
    user_input = input("You: ")

    print("Chatbot: ", end="", flush=True) #Prints the chatbot's response on the same line as "Chatbot: "

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b", #this specifies the model we want the user to be able to talk to
            
            #We have a system and user message. One that tells the AI how it should behave and the user role will allow us to pass the users inputs into the chatbot.
            messages=[
                {"role": "system", "content": role},
            {"role": "user", "content": prompt}
        ]
    )
        return response.choices[0].message.content

    #This will handle any rate limit issues that we run into
    except groq.RateLimitError:
        return "Sorry, but you have reached your API requests limit. Please try again later."
        print("Sorry, but you have reached your API requests limit. Please try again later.")
    #This will handle any other issues/errors that arise
    except Exception as e: 
        print(f"An error occurred: {e}")
        return f"An error occurred: {e}"

    return response.choices[0].message.content

    