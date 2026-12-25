#We want to import the chat with teach function so that users can chat with the AI and get studying assistance

from AI import chat_with_teacher
from flask import Flask, render_template, jsonify, request, redirect
import os

app = Flask(__name__) #Needed to set up the actual app
groq_api_key = os.environ.get("GROQ_API_KEY")


#This will take us to our main page where students can chat with the AI
@app.route("/")
def index():
    return render_template("index.html")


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





if __name__ == "__main__": #Run only if launched from this terminal
    app.run(debug=True, host="0.0.0.0", port=4000)