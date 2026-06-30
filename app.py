from flask import Flask,render_template,request
import os 
import uuid
from utils.pdf_reader import extract_text
from agents.resume_agent import analyze_resume
from agents.document_classifier import classify_document



app=Flask(__name__)


UPLOAD_FOLDER="uploads"
ALLOWED_EXTENTIONS=[".pdf"]


@app.route("/")
def home():
    return render_template(
        "index.html",
        analysis=None
    )


@app.route("/uploads",methods=["POST"])
def upload_file():
    file=request.files.get("the_file")
    
    if file is None or file.filename=="":
        return "Please select a PDF"
    
    extension=os.path.splitext(file.filename)[1].lower()

    if extension not in ALLOWED_EXTENTIONS:
        return "Only pdf files are allowed"

    unique_filename=str(uuid.uuid4())+extension

    save_path=os.path.join(UPLOAD_FOLDER,unique_filename)
    
    file.save(save_path)
    
    resume_text=extract_text(save_path)
    print("========== EXTRACTED TEXT ==========")
    print(resume_text[:1000])   # print first 1000 characters
    print("===================================")
    
    document=classify_document(resume_text)
    print(document)
    if document["is_resume"]:
        
        analysis=analyze_resume(resume_text)

        return render_template(
            "index.html",
            analysis=analysis
        )
    else:
        return "Not a Resume"

if __name__=="__main__":
    app.run(debug=True)