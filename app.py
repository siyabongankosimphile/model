import os
import pdfplumber
import re
from flask import Flask, request, render_template_string

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

HTML_FORM = '''
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Transcript Average Calculator</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #6a11cb 0%, #2575fc 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
            width: 100%;
            max-width: 800px;
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #2575fc 0%, #6a11cb 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
            font-weight: 600;
        }
        
        .header p {
            font-size: 1.1rem;
            opacity: 0.9;
        }
        
        .content {
            padding: 40px;
        }
        
        .upload-section {
            border: 2px dashed #2575fc;
            border-radius: 15px;
            padding: 40px 20px;
            text-align: center;
            background: #f8f9ff;
            margin-bottom: 30px;
            transition: all 0.3s ease;
        }
        
        .upload-section:hover {
            border-color: #6a11cb;
            background: #f0f3ff;
        }
        
        .upload-icon {
            font-size: 4rem;
            color: #2575fc;
            margin-bottom: 20px;
        }
        
        .upload-text {
            font-size: 1.2rem;
            color: #333;
            margin-bottom: 25px;
        }
        
        .file-input {
            display: none;
        }
        
        .file-label {
            background: linear-gradient(135deg, #2575fc 0%, #6a11cb 100%);
            color: white;
            padding: 15px 40px;
            border-radius: 50px;
            font-size: 1.1rem;
            font-weight: 500;
            cursor: pointer;
            display: inline-block;
            transition: all 0.3s ease;
            box-shadow: 0 5px 15px rgba(37, 117, 252, 0.3);
        }
        
        .file-label:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(37, 117, 252, 0.4);
        }
        
        .submit-btn {
            background: linear-gradient(135deg, #2ecc71 0%, #27ae60 100%);
            color: white;
            border: none;
            padding: 18px 50px;
            border-radius: 50px;
            font-size: 1.2rem;
            font-weight: 500;
            cursor: pointer;
            display: block;
            margin: 30px auto 0;
            transition: all 0.3s ease;
            box-shadow: 0 5px 15px rgba(46, 204, 113, 0.3);
            width: 100%;
            max-width: 300px;
        }
        
        .submit-btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(46, 204, 113, 0.4);
        }
        
        .submit-btn:active {
            transform: translateY(-1px);
        }
        
        .results-section {
            background: linear-gradient(135deg, #f8f9ff 0%, #eef2ff 100%);
            border-radius: 15px;
            padding: 30px;
            margin-top: 30px;
            {% if average %}display: block;{% else %}display: none;{% endif %}
            animation: fadeIn 0.5s ease;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .results-title {
            color: #333;
            font-size: 1.8rem;
            margin-bottom: 25px;
            text-align: center;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
        }
        
        .average-container {
            background: white;
            border-radius: 15px;
            padding: 25px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.05);
            margin-bottom: 30px;
        }
        
        .average-label {
            font-size: 1.2rem;
            color: #666;
            margin-bottom: 10px;
        }
        
        .average-value {
            font-size: 3.5rem;
            font-weight: 600;
            background: linear-gradient(135deg, #2575fc 0%, #6a11cb 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .marks-container {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.05);
        }
        
        .marks-title {
            font-size: 1.3rem;
            color: #333;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .marks-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(70px, 1fr));
            gap: 15px;
        }
        
        .mark-item {
            background: linear-gradient(135deg, #f0f3ff 0%, #e6ebff 100%);
            border-radius: 10px;
            padding: 15px 5px;
            text-align: center;
            font-weight: 500;
            color: #2575fc;
            font-size: 1.2rem;
            transition: all 0.2s ease;
        }
        
        .mark-item:hover {
            transform: translateY(-3px);
            box-shadow: 0 5px 10px rgba(37, 117, 252, 0.2);
        }
        
        .no-marks {
            text-align: center;
            color: #666;
            font-style: italic;
            padding: 20px;
        }
        
        .stats {
            display: flex;
            justify-content: space-around;
            margin-top: 20px;
            flex-wrap: wrap;
            gap: 15px;
        }
        
        .stat-item {
            text-align: center;
            padding: 15px;
            background: white;
            border-radius: 10px;
            flex: 1;
            min-width: 150px;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.05);
        }
        
        .stat-value {
            font-size: 2rem;
            font-weight: 600;
            color: #2575fc;
            margin-bottom: 5px;
        }
        
        .stat-label {
            color: #666;
            font-size: 0.9rem;
        }
        
        .footer {
            text-align: center;
            padding: 20px;
            color: #666;
            font-size: 0.9rem;
            border-top: 1px solid #eee;
            margin-top: 30px;
        }
        
        @media (max-width: 768px) {
            .header h1 {
                font-size: 2rem;
            }
            
            .content {
                padding: 25px;
            }
            
            .marks-grid {
                grid-template-columns: repeat(auto-fill, minmax(60px, 1fr));
            }
            
            .stat-item {
                min-width: 120px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1><i class="fas fa-graduation-cap"></i> Transcript Analyzer</h1>
            <p>Upload your transcript PDF to calculate your average score</p>
        </div>
        
        <div class="content">
            <form method="post" enctype="multipart/form-data">
                <div class="upload-section">
                    <div class="upload-icon">
                        <i class="fas fa-file-pdf"></i>
                    </div>
                    <div class="upload-text">
                        <h3>Select Your Transcript PDF</h3>
                        <p>Only PDF files are supported</p>
                    </div>
                    <input type="file" name="transcript" id="fileInput" class="file-input" accept=".pdf" required>
                    <label for="fileInput" class="file-label">
                        <i class="fas fa-cloud-upload-alt"></i> Choose File
                    </label>
                    <p id="fileName" style="margin-top: 15px; color: #666;"></p>
                </div>
                
                <button type="submit" class="submit-btn">
                    <i class="fas fa-calculator"></i> Calculate Average
                </button>
            </form>
            
            {% if average %}
            <div class="results-section" id="resultsSection">
                <h2 class="results-title">
                    <i class="fas fa-chart-line"></i> Analysis Results
                </h2>
                
                <div class="average-container">
                    <div class="average-label">Your Average Score</div>
                    <div class="average-value">{{ average }}</div>
                </div>
                
                <div class="stats">
                    <div class="stat-item">
                        <div class="stat-value">{{ marks|length }}</div>
                        <div class="stat-label">Total Courses</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-value">
                            {% if marks %}
                                {{ marks|max }}
                            {% else %}
                                0
                            {% endif %}
                        </div>
                        <div class="stat-label">Highest Mark</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-value">
                            {% if marks %}
                                {{ marks|min }}
                            {% else %}
                                0
                            {% endif %}
                        </div>
                        <div class="stat-label">Lowest Mark</div>
                    </div>
                </div>
                
                <div class="marks-container">
                    <h3 class="marks-title">
                        <i class="fas fa-list-ol"></i> Extracted Marks
                    </h3>
                    {% if marks %}
                    <div class="marks-grid">
                        {% for mark in marks %}
                        <div class="mark-item">{{ mark }}</div>
                        {% endfor %}
                    </div>
                    {% else %}
                    <div class="no-marks">
                        <i class="fas fa-exclamation-circle"></i> No marks were found in the transcript
                    </div>
                    {% endif %}
                </div>
            </div>
            {% endif %}
        </div>
        
        <div class="footer">
            <p>Transcript Average Calculator &copy; 2023 | Secure & Private Processing</p>
        </div>
    </div>

    <script>
        // Show selected file name
        document.getElementById('fileInput').addEventListener('change', function(e) {
            const fileName = document.getElementById('fileName');
            if (this.files.length > 0) {
                fileName.textContent = 'Selected: ' + this.files[0].name;
                fileName.style.color = '#2575fc';
                fileName.style.fontWeight = '500';
            } else {
                fileName.textContent = '';
            }
        });
        
        // Show results section if average exists
        document.addEventListener('DOMContentLoaded', function() {
            const resultsSection = document.getElementById('resultsSection');
            if (resultsSection) {
                resultsSection.style.display = 'block';
            }
        });
        
        // Form submission animation
        document.querySelector('form').addEventListener('submit', function(e) {
            const submitBtn = document.querySelector('.submit-btn');
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
            submitBtn.disabled = true;
        });
    </script>
</body>
</html>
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