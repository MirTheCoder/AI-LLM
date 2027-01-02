import base64
from fpdf import FPDF
import re
from ddgs import DDGS

#Tools page will handle the functions that our AI will be using or editing its response format to fit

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

#This will allow the AI to use dux distributed global search to search for helpful results for the user to view and look at
def web_search(query: str, max_results: int = 10):
    vidList = []
    try:
        with DDGS() as ddgs:
            results = list(ddgs.videos(query, max_results=max_results)) #Helps give us a list of results for our query
            for r in results:
                val = {
                    "title": r.get("title"),
                    "description": r.get("description"),
                    "url": r.get("embed_url"),
                    "published": r.get("published"),
                    "publisher": r.get("publisher"),
                    "uploader": r.get("uploader")
                }
                vidList.append(val)

        return {"success": True, "results": vidList}
    except Exception as e:
        print("Error while trying to search for results: ", e)
        return{"success": False, "message": "It did not work"}

#We will use this to describe our functions to the AI so that it can use the functions accordingly to do its tasks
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