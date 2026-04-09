from flask import Flask, render_template, request
import PyPDF2
import re
from skills import skills_list

app = Flask(__name__)

def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text.lower()

def find_skills(text):
    found = []
    for skill in skills_list:
        if re.search(r'\b' + re.escape(skill) + r'\b', text):
            found.append(skill)
    return found

def calculate_score(found_skills):
    return int((len(found_skills) / len(skills_list)) * 100)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['resume']

    if file:
        text = extract_text(file)
        found_skills = find_skills(text)
        score = calculate_score(found_skills)
        missing_skills = [s for s in skills_list if s not in found_skills]

        return render_template(
            'result.html',
            skills=found_skills,
            score=score,
            missing=missing_skills
        )

    return "No file uploaded"

if __name__ == '__main__':
    print("App is starting...")
    app.run(debug=True, port=8000)