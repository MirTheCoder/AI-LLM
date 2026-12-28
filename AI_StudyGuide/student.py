#We want to import the chat with teach function so that users can chat with the AI and get studying assistance

from AI import chat_with_teacher, flash_card_content,quiz_content
from flask import Flask, render_template, jsonify, request, redirect
import os

app = Flask(__name__) #Needed to set up the actual app
groq_api_key = os.environ.get("GROQ_API_KEY")


#This will take us to our main page where students can chat with the AI
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/flashcard")
def flashCard():
    return render_template("flashcards.html")

@app.route("/quiz")
def quiz():
    return render_template("quiz.html")


#This is the route our frontend will call to submit users questions to the AI
@app.route("/askTeach", methods=["POST"])
def askTeach():
    if request.method == "POST":
        question = request.form["question"]
        #We are using the try statment to ensure that our code does not crash just because the code failed
        try:
            answer = chat_with_teacher(question)
            #Here we will check whether we were able to successfully get an answer from our AI
            if(answer.get("success")):
                return jsonify({"success": True, "status": 200, "message": answer.get("content")})
            elif(not answer.get("success")):
                print(answer.message) #Just so that we can view the issue at hand
                return jsonify({"success": False, "status": 400, "message": answer.get("message")})
        except Exception as e:
            return jsonify({"error": str(e), "status": 400, "success": False});


#This will be the route that handles getting the information in flash card format for our front end code to create the flash cards
@app.route("/get-flashcard-content", methods=["POST"])
def getFlashCardContent():
    if request.method == "POST":
        question = request.form["question"]
        try:
            cards = flash_card_content(question) #We will send the users question back to the AI so that it can generate flashcards for the given topic
            # Here we will check whether we were able to successfully get an answer from our AI
            if (cards.get("success")):
                return jsonify({"success": True, "status": 200, "message": cards.get("content")})
            elif (not cards.get("success")):
                print(cards.message)  # Just so that we can view the issue at hand
                return jsonify({"success": False, "status": 400, "message": cards.get("message")})
        except Exception as e:
            return jsonify({"message": str(e), "status": 400, "success": False})


#This will help us get our quiz information for our quiz page
@app.route("/get-quiz-content", methods=["POST"])
def getQuizContent():
    if request.method == "POST":
        question = request.form["question"] #We get the data labeled question within the frontends POST request
        try:
            cards = quiz_content(question) #We will send the users question back to the AI so that it can generate flashcards for the given topic
            # Here we will check whether we were able to successfully get an answer from our AI
            if (cards.get("success")):
                return jsonify({"success": True, "status": 200, "message": cards.get("content")})
            elif (not cards.get("success")):
                print(cards.message)  # Just so that we can view the issue at hand
                return jsonify({"success": False, "status": 400, "message": cards.get("message")})
        except Exception as e:
            return jsonify({"message": str(e), "status": 400, "success": False})






if __name__ == "__main__": #Run only if launched from this terminal
    app.run(debug="true", host="0.0.0.0", port=4000)