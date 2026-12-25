#We want to import the chat with teach function so that users can chat with the AI and get studying assistance
from http.cookiejar import debug

from AI import chat_with_teacher
from flask import Flask, render_template, jsonify, request, redirect
import os

app = Flask(__name__) #Needed to set up the actual app
groq_api_key = os.environ.get("GROQ_API_KEY")









if __name__ == "__main__": #Run only if launched from this terminal
    app.run(debug=True, host="0.0.0.0", port=4000)