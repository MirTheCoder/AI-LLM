#We want to import the chat with teach function so that users can chat with the AI and get studying assistance

from AI import chat_with_teacher, flash_card_content,quiz_content
from flask import Flask, render_template, jsonify, request, redirect
import os
from fpdf import FPDF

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

@app.route("/cheat-sheet")
def cheatSheet():
    return render_template("cheat_sheet.html")

#We will use this function as a way to generate pdfs for the user by taking the AI's response to the users prompt and turning it into a string
def create_cheat_sheet(filename, document_title, sections) -> str:
    content = None
    pdf = FPDF() #Needed to begin creating the pdf
    pdf.set_auto_page_break(auto=True, margin=15) #Auto generates or adds a page for us when we get near the end
    pdf.add_page() #Starts us off on our first page

    pdf.set_font('Courier', style="", size=18) #Sets the font size for us

    pdf.multi_cell(0, 10, text=document_title, border=0, align="C", fill=False) #This will tell our function to automatically move the text down to the next line if it reaches the far right end
    pdf.ln(6) #Spacing between lines

    for section in sections:
        heading = section.get("heading", "")
        content = section.get("content", "")

        #Needed to replace certain brackets within the AI's response with brackets that the font style supports
        for old, new in [("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("—", "-"), ("–", "-")]:
            heading = heading.replace(old, new)
            content = content.replace(old, new)

        if heading:
            pdf.set_font("Helvetica", style="BU", size=14) #Size 14, font is Helvetica, and its Bold plus Underline
            pdf.multi_cell(0, 8, text=heading) #a width of zero tells our code to keep the line going until we get to the far right of the page
            pdf.ln(1)

        if content:
            pdf.set_font("times", size=12)
            pdf.multi_cell(0, 6, text=content)
            pdf.ln(4.23)

        if not filename.endswith(".pdf"):
            filename += ".pdf"

        pdf.output(filename)

    pdf.output("Cheat_Sheet.pdf")


if __name__ == "__main__": #Run only if launched from this terminal
    app.run(debug="true", host="0.0.0.0", port=4000)