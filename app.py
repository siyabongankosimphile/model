import os
import pdfplumber
import re
from flask import Flask, request, render_template_string

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

HTML_FORM = '''
<!doctype html>
<title>Transcript Average Calculator</title>
<h2>Upload Transcript PDF</h2>
<form method=post enctype=multipart/form-data>
  <input type=file name=transcript>
  <input type=submit value=Upload>
</form>
{% if average %}
  <h3>Average: {{ average }}</h3>
  <p>Extracted Marks: {{ marks }}</p>
{% endif %}
'''

def extract_marks_from_pdf(file_path):
    marks = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            found = re.findall(r'\b(\d{2,3})\b\s+(PASS|FAIL)', text)
            for mark, status in found:
                if mark.isdigit():
                    marks.append(int(mark))
    return marks

def calculate_average(marks):
    if not marks:
        return 0
    return round(sum(marks) / len(marks), 2)

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    average = None
    marks = []
    if request.method == 'POST':
        f = request.files['transcript']
        file_path = os.path.join(UPLOAD_FOLDER, f.filename)
        f.save(file_path)
        marks = extract_marks_from_pdf(file_path)
        average = calculate_average(marks)
    return render_template_string(HTML_FORM, average=average, marks=marks)

if __name__ == '__main__':
    app.run(debug=True)
