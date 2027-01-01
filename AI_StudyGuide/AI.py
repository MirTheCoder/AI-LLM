import sys
from dotenv import load_dotenv
from groq import BaseModel, Groq #Lets us talk to the Groq AI models
import os
import groq
import json

from fpdf import FPDF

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


# We are creating a function that will allow users to send requests to our groq API in order to create flash cards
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


# This function formats the AI to give us quiz questions as a response
def quiz_content(prompt):
    # This will allow us to control how our AI will respond to the users prompts
    system_role = """You are a quiz maker for a study website. The user will give you a topic, a question, or study notes.

                        Rules:
                        - Make 5 questions, unless the user asks for a different number.
                        - For each question, I want it to be multiple choice, and I want you to give them at least three choices
                        - If the topic is broad, cover its most important introductory concepts
                        - If the user gives notes, only use facts from those notes.
                        - Keep questions clear and answers to 1-2 sentences.
                        - I also want you to add an answer status to each question you return as well, but I want you to set it to "pending" as shown below
                        - Return an empty list only if the input is gibberish or contains nothing to study.

                        Respond only with JSON in this format:
                        {" "cards": [
                        {
                          "question": "Question text here",
                          "answers": ["Option A", "Option B", "Option C", "Option D"],
                          "correctIndex": 0,
                          "explanation": "Brief reason why the answer is correct",
                          "answerStatus": "pending"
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
                "content": cards}  # Return the list of questions and answers so that we can use it to create a quiz

    # This will handle any rate limit issues that we run into
    except groq.RateLimitError:
        return {"success": False, "message": "Rate limit exceeded, please try again later."}
        print("Sorry, but you have reached your API requests limit. Please try again later.")
    # This will handle any other issues/errors that arise
    except Exception as e:
        print(f"An error occurred: {e}")
        return {"success": False, "message": f"An error occurred: {e}"}


#We will use this to describe to our AI how to use the function
tools = [
    {
      "type": "function",
      "function": {
        "name": "create_cheat_sheet",
        "description": "Creates a cheat sheet pdf for users that consist of a title, headers, and content",
        "parameters": {
          "type": "object",
          "properties": {
            "filename": {
              "type": "string",
              "description": "States the name of the document"
            },
            "document_title": {
              "type": "string",
              "description": "The title we will put at the topic of the pdf document when we write into it"
            },
            "sections": {
                        "type": "array",
                        "description": "Ordered list of document sections",
                        "items": {
                            "type": "object",
                            "properties": {
                                "heading": {
                                    "type": "string",
                                    "description": "Subheading for this section"
                                },
                                "content": {
                                    "type": "string",
                                    "description": "Paragraph text for this section"
                                }
                            },
                            "required": ["heading", "content"]
                }
            }
          },
          "required": ["filename", "document_title", "sections"] #This lets our AI know exactly which fields our parameters for our function require
        }
      }
    },

    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for the latest videos on a topic",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "search query for videos"},
                    "max_results": {"type": "integer", "description": "The maximum number of results that will be returned from the search"}
                },
                "required": ["query"]
            }
        }
    }
  ]


# We are creating a function that will allow users to send requests to our groq API in order for it to teach them.
def cheat_sheet(prompt):
    # This will allow us to control how our AI will respond to the users prompts
    system_role = """You are a helpful teaching assistant that helps to create a cheat sheet that students can refer to during their test and exams,
                    I also have provided you with a tool that will help write the document out for you as well. Always use that tool  to create the
                    cheat sheet
                    
                    
                    The text is printed directly into a PDF, so write PLAIN TEXT only:
                    - No LaTeX (no backslashes, \\( \\), \\[ \\], or & alignment).
                    - No Markdown (no **, *, # or tables).
                    - Write math with keyboard characters: A * x = b, m x n, c_ij, M^(-1), !=, ->
                    - Write each matrix row on its own line, padded with spaces so columns line up:
                      A = [ 2   1  -1]
                          [-3  -1   2]
                          [-2   1   2]
                    - Present comparisons as bulleted lines instead of tables.
                    """

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",  # the model that generates the flashcards
            messages=[
                {"role": "system", "content": system_role},  # how the AI should behave
                {"role": "user", "content": prompt}  # what the user typed
            ],
            tools=tools,
            tool_choice="auto"
        )

        # loads the JSON data into our material variable
        material = response.choices[0].message

        #Because we are using a tool call for this, the message content may be found in tool calls rather than message.content
        if material.tool_calls:
            # The arguments arrive as a JSON string, so parse them into a dict
            args = json.loads(material.tool_calls[0].function.arguments)
            return {"success": True, "content": args}

            # This is in case the model fades the tool call and just responds in plain text
        return {"success": False, "message": material.content or "No content returned."}
        # We will return the json data back to our student.py function so that the response can be used to create a cheat sheet

    # This will handle any rate limit issues that we run into
    except groq.RateLimitError:
        print("Sorry, but you have reached your API requests limit. Please try again later.")
        return {"success": False, "message": "Rate limit exceeded, please try again later."}
    # This will handle any other issues/errors that arise
    except Exception as e:
        print(f"An error occurred: {e}")
        return {"success": False, "message": f"An error occurred: {e}"}


# We are creating a function in which teh AI will help  users find resources (preferably YouTube videos) to provide them with video lessons
#and deeper aid
def video_search(prompt):
    # This will allow us to control how our AI will respond to the users prompts
    system_role = """
                   You are a helpful study buddy that finds the best videos and learning resources to help students understand their coursework and prepare for exams. Use the "web_search" tool to locate relevant videos and resources.

                    When building a search query from the user's input:
                    1. Identify the core concept:
                       - For a direct question: Strip out filler words, greetings, and emotional context (e.g., "my brain is fried"). Extract the exact subject, topic, and specific concept being asked about.
                       - For uploaded class notes, slides, or handouts: Ignore course numbers, slide headers, and administrative text. Identify the primary topic and the 1-2 most important or difficult concepts covered.
                       - If the topic is broad, just search for videos that relate to the core concepts of the topic or just search the topic if need be
                    2. Optimize the query for video/resource search:
                       - Keep each query concise (ideally 4-8 keywords).
                       - Include helpful learning modifiers when relevant (e.g., "explained", "visual intuition", "tutorial", "worked examples", "crash course", "no proofs").
                       - Match the user's level when implied (e.g., introductory, beginner, AP, college).
                       - Avoid overly strict phrasing (like "under 15 minutes for people who hate math") that could return zero results.
                    """

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",  # the model that generates the flashcards
            messages=[
                {"role": "system", "content": system_role},  # how the AI should behave
                {"role": "user", "content": prompt}  # what the user typed
            ],
            tools=tools,
            tool_choice="auto"
        )

        # loads the JSON data into our material variable
        material = response.choices[0].message

        # Because we are using a tool call for this, the message content may be found in tool calls rather than message.content
        if material.tool_calls:
            # The arguments arrive as a JSON string, so parse them into a dict
            args = json.loads(material.tool_calls[0].function.arguments)
            return {"success": True, "content": args}

            # This is in case the model fades the tool call and just responds in plain text
        return {"success": False, "message": material.content or "No content returned."}
        # We will return the json data back to our student.py function so that the response can be used to create a cheat sheet

    # This will handle any rate limit issues that we run into
    except groq.RateLimitError:
        print("Sorry, but you have reached your API requests limit. Please try again later.")
        return {"success": False, "message": "Rate limit exceeded, please try again later."}
    # This will handle any other issues/errors that arise
    except Exception as e:
        print(f"An error occurred: {e}")
        return {"success": False, "message": f"An error occurred: {e}"}