from flask import Flask, render_template, request
import os
from utils import extract_text_from_pdf
from model import rank_resumes

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if not exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/")
def home():
    return render_template("Index.html")


@app.route("/rank", methods=["POST"])
def rank():
    job_description = request.form["job_description"]
    uploaded_files = request.files.getlist("resumes")

    resume_texts = []
    resume_names = []

    for file in uploaded_files:
        if file.filename.endswith(".pdf"):
            file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(file_path)

            text = extract_text_from_pdf(file_path)
            resume_texts.append(text)
            resume_names.append(file.filename)

    if not resume_texts:
        return "No valid PDF files uploaded."

    ranked_results = rank_resumes(resume_texts, job_description)

    # Attach filename with score
    final_results = []
    for index, score in ranked_results:
        final_results.append((resume_names[index], round(float(score) * 100, 2)))

    return render_template("results.html", results=final_results)


if __name__ == "__main__":
    app.run(debug=True)