#We want to import the chat with teach function so that users can chat with the AI and get studying assistance

from AI import chat_with_teacher, flash_card_content,quiz_content, cheat_sheet
from flask import Flask, render_template, jsonify, request, redirect, Response
import os
from fpdf import FPDF
import re
import base64

app = Flask(__name__) #Needed to set up the actual app
groq_api_key = os.environ.get("GROQ_API_KEY")


#This will turn the LaTex that the AI sends back to us into plain text that we can easily read, we also need to change some quotation marks
#to support our fonts that can't handle all unicode
def clean(text):
    try:
        #Since backslash is a regular expression, we need to look for those regular expressions and replace them with the spaces or line changes that they represent
        if "\\begin" in text:
            text = text.replace("&", " ")          # matrix column separators
            text = re.sub(r"\\\\", "\n", text)     # matrix row breaks
        text = re.sub(r"\\(begin|end)\{\w+\}", "", text)
        text = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", text) #handles issues with fractions

        symbols = {"times": "×", "cdot": "·", "neq": "≠", "leq": "≤",
                   "geq": "≥", "to": "→", "det": "det", "quad": "  "}
        text = re.sub(r"\\([A-Za-z]+)",
                      lambda m: symbols.get(m.group(1), m.group(1)), text) #looks for letter smbols and replaces it with the actual symbol

        text = re.sub(r"\\[()\[\],;]", "", text)   # \( \) \[ \] and spacing
        text.replace("**", "")

        replacements = {
            "’": "'", "‘": "'", "“": '"', "”": '"',
            "—": "-", "–": "-", "‑": "-",
            "→": "->", "≤": "<=", "≥": ">=",
            "≠": "!=", "×": "x", "\u202f": " ",
        }
        for old, new in replacements.items():
            text = text.replace(old, new)

        text = text.replace("**", "")
        return text.encode("latin-1", "replace").decode("latin-1")
    except Exception as e:
        print("Error while trying to clean up the text: ", e)
        return "It did not work"


#We will use this function as a way to generate pdfs for the user by taking the AI's response to the users prompt and turning it into a string
def create_cheat_sheet(filename, document_title, sections):
    try:
        pdf = FPDF() #Needed to begin creating the pdf
        pdf.set_auto_page_break(auto=True, margin=15) #Auto generates or adds a page for us when we get near the end
        pdf.add_page() #Starts us off on our first page

        pdf.set_font('Courier', style="", size=18) #Sets the font size for us

        pdf.multi_cell(0, 10, text=clean(document_title), border=0, align="C", fill=False) #This will tell our function to automatically move the text down to the next line if it reaches the far right end
        pdf.ln(6) #Spacing between lines

        for section in sections:
            heading = clean(section.get("heading", ""))
            content = clean(section.get("content", ""))


            if heading:
                pdf.set_font("Helvetica", style="BU", size=14) #Size 14, font is Helvetica, and its Bold plus Underline
                pdf.multi_cell(0, 8, text=heading, align="L") #a width of zero tells our code to keep the line going until we get to the far right of the page
                pdf.ln(1)

            if content:
                pdf.set_font("times", size=12)
                pdf.multi_cell(0, 6, text=content, align="L")
                pdf.ln(4.23)

            if not filename.endswith(".pdf"):
                filename += ".pdf"

        pdf_bytes = bytes(pdf.output()) #Will will store our pdf in memory in order to send it directly to our mongodb
        encoded_bytes = base64.b64encode(pdf_bytes).decode('utf-8')
        return {"data": encoded_bytes, "filename": filename} #Send back the encoded bytes and filename
            #We will for now save it locally to a folder within our system
        #pdf.output(f"cheat_sheet_docs/{filename}")
    except Exception as e:
        print(f"Error while trying to create the pdf cheat sheet: {e}") #Allows us to see what the problem is if a problem arises
        return e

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
    app.run( debug=True, host="0.0.0.0", port=4000)