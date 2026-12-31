#We want to import the chat with teach function so that users can chat with the AI and get studying assistance

from AI import chat_with_teacher, flash_card_content,quiz_content, cheat_sheet, video_search
from flask import Flask, render_template, jsonify, request, redirect, Response
from tools import clean, create_cheat_sheet, web_search
import os
from fpdf import FPDF
import re
import base64

app = Flask(__name__) #Needed to set up the actual app
groq_api_key = os.environ.get("GROQ_API_KEY")


#This will turn the LaTex that the AI sends back to us into plain text that we can easily read, we also need to change some quotation marks
#to support our fonts that can't handle all unicode

#We will use this function to first ask the AI for a more refined prompt and then use that prompt to search for video results via our function
#That borrows duck go search engine
@app.route("/get_videos",methods=["POST"])
def search():
    if request.method != "POST":
        return jsonify({"success": False, "message": "Please send a POST request"}), 405

    try:
        prompt = request.form["question"]
        refined_prompt = video_search(prompt)
        print("AI's prompt summary: ", refined_prompt)  # I just want to see some of AI's summaries

        content = (refined_prompt.get("content") or {}) if refined_prompt.get("success") else {}
        query = content.get("query")

        if not query:
            return jsonify({"success": False, "message": "We were unable to get results, please try editing your search prompt"})

        # Default to 10 if the user didn't ask for a specific number
        max_results = content.get("max_results") or 10
        searchResults = web_search(query, max_results)

        if searchResults.get("success"):
            return jsonify({"success": True, "results": searchResults.get("results")})

        return jsonify({"success": False, "message": "We were unable to get results, please try again later"})

    except Exception as e:
        print("Error in function 'search' while trying to get the videos:", e)
        return jsonify({"success": False, "message": "Something went wrong"}), 500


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

@app.route("/cheat-sheet")
def cheatSheet():
    return render_template("cheat_sheet.html")

@app.route("/videos")
def videos():
    return render_template("videos.html")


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

#This route will be used to call the AI to give us the content of the cheat sheet so that we can call our other function to generate the cheat sheet
@app.route("/cheat-sheet-material", methods=["POST"])
def getPdfMaterial():
    if request.method == "POST":
        question = request.form["question"]  # We get the data labeled question within the frontends POST request
        try:
            material = cheat_sheet(question)
            content = material.get("content")
            #We will call the function and fill it with the data we got from our AI
            file = create_cheat_sheet(content.get("filename"), content.get("document_title"), content.get("sections"))
            #if (material.get("success")):
                #print(f"Material content: {material.get("content")}")
                #return jsonify({"success": True, "status": 200, "message": material.get("content")})
            #elif (not material.get("success")):
                #print(material.message)  # Just so that we can view the issue at hand
                #return jsonify({"success": False, "status": 400, "message": material.get("message")})
            return jsonify({"success": True,"status": 200,"bytes": file.get("data"), "filename": file.get("filename")}) #Sending our pdf data to our frontend via base64 encoding, also sending the file name as well
        #
        except Exception as e:
            print("Error while trying to call the function that creates the cheat_sheet_pdf: ", e)
            return jsonify({"success": True, "status": 200, "message":"It worked"})
            #return jsonify({"message": str(e), "status": 400, "success": False})





if __name__ == "__main__": #Run only if launched from this terminal
    app.run(debug=True, host="0.0.0.0", port=4000)