from dotenv import load_dotenv
from groq import BaseModel, Groq #Lets us talk to the Groq AI models
import os
import groq
import json

load_dotenv() #Needed in order to load our .env file

groq_api_key = os.getenv("GROQ_API_KEY") # Load the API key from the .env file
client = Groq(api_key=groq_api_key) #This will use our API key to connect us to the Groq API

print("Chat bot is ready! Type your message and press Enter to chat. Type 'exit' to quit.")


#When the code is running, it will keep a chat stream going until the user types 'exit'


#We are creating a function that will allow users to send requests to our groq API in order for it to teach them.
def chat_with_teacher(prompt, role="You are a helpful tutor that will help students with their studies and answer their questions."):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b", #this specifies the model we want the user to be able to talk to
            
            #We have a system and user message. One that tells the AI how it should behave and the user role will allow us to pass the users inputs into the chatbot.
            messages=[
                {"role": "system", "content": role},
            {"role": "user", "content": prompt}
        ]
        )
        return {"success": True, "content": response.choices[0].message.content or ""} #Assuring that our function will return a string if we are able to reach the AI

    #This will handle any rate limit issues that we run into
    except groq.RateLimitError:
        return {"success": False, "message": "Rate limit exceeded, please try again later."}
        print("Sorry, but you have reached your API requests limit. Please try again later.")
    #This will handle any other issues/errors that arise
    except Exception as e: 
        print(f"An error occurred: {e}")
        return {"success": False, "message": f"An error occurred: {e}"}

    return response.choices[0].message.content


# We are creating a function that will allow users to send requests to our groq API in order for it to teach them.
def flash_card_content(prompt):

    #This will allow us to control how our AI will respond to the users prompts
    system_role = """You are a flashcard maker for a study website. The user will give you a topic, a question, or study notes.

                        Rules:
                        - Make 8 cards, unless the user asks for a different number.
                        - If the topic is broad, cover its most important introductory concepts, one per card.
                        - If the user gives notes, only use facts from those notes.
                        - Keep questions clear and answers to 1-2 sentences.
                        - Return an empty list only if the input is gibberish or contains nothing to study.
                        
                        Respond only with JSON in this format:
                        {"cards": [{"question": "...", "answer": "..."}]}"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",  # the model that generates the flashcards
            messages=[
                {"role": "system", "content": system_role},  # how the AI should behave
                {"role": "user", "content": prompt}  # what the user typed
            ],
            #This tells the AI to send us its answers/response in JSON format
            response_format={"type": "json_object"}
        )

        #loads the JSON data into our cards variable
        cards = json.loads(response.choices[0].message.content)["cards"]
        return {"success": True, "content": cards}  # Return the list of question and answer so that we can create cards out of them

    # This will handle any rate limit issues that we run into
    except groq.RateLimitError:
        return {"success": False, "message": "Rate limit exceeded, please try again later."}
        print("Sorry, but you have reached your API requests limit. Please try again later.")
    # This will handle any other issues/errors that arise
    except Exception as e:
        print(f"An error occurred: {e}")
        return {"success": False, "message": f"An error occurred: {e}"}


# We are creating a function that will allow users to send requests to our groq API in order for it to teach them.
def quiz_content(prompt):
    # This will allow us to control how our AI will respond to the users prompts
    system_role = """You are a quiz maker for a study website. The user will give you a topic, a question, or study notes.

                        Rules:
                        - Make 5 questions, unless the user asks for a different number.
                        - For each question, I want it to be multiple choice, and I want you to give them at least three choices
                        - If the topic is broad, cover its most important introductory concepts, one per card.
                        - If the user gives notes, only use facts from those notes.
                        - Keep questions clear and answers to 1-2 sentences.
                        - I also want you to add an answer choice to each question you return as well, but I want you to set it to "pending" as shown below
                        - Return an empty list only if the input is gibberish or contains nothing to study.

                        Respond only with JSON in this format:
                        {" "cards": [
                        {
                          "question": "Question text here",
                          "answers": ["Option A", "Option B", "Option C", "Option D"],
                          "correctIndex": 0,
                          "explanation": "Brief reason why the answer is correct",
                          "answerChoice": "pending"
                        }
                      ]}"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",  # the model that generates the flashcards
            messages=[
                {"role": "system", "content": system_role},  # how the AI should behave
                {"role": "user", "content": prompt}  # what the user typed
            ],
            # This tells the AI to send us its answers/response in JSON format
            response_format={"type": "json_object"}
        )

        # loads the JSON data into our cards variable
        cards = json.loads(response.choices[0].message.content)["cards"]
        return {"success": True,
                "content": cards}  # Return the list of question and answer so that we can create cards out of them

    # This will handle any rate limit issues that we run into
    except groq.RateLimitError:
        return {"success": False, "message": "Rate limit exceeded, please try again later."}
        print("Sorry, but you have reached your API requests limit. Please try again later.")
    # This will handle any other issues/errors that arise
    except Exception as e:
        print(f"An error occurred: {e}")
        return {"success": False, "message": f"An error occurred: {e}"}