# Transcript Analyzer - Flask Web Application

## 📋 Project Overview
A Python-based web application that extracts marks from academic transcripts (PDF format) and calculates the average score. Built with Flask, PDF processing capabilities, and a modern, responsive user interface.

## ✨ Features

### **Core Functionality**
- **PDF Processing**: Extracts numerical marks from transcript PDFs
- **Average Calculation**: Computes average score from extracted marks
- **Pattern Recognition**: Uses regex to identify marks with PASS/FAIL status
- **File Management**: Secure upload and storage system

### **User Interface**
- **Modern Design**: Gradient-based aesthetic with smooth animations
- **Responsive Layout**: Works on desktop, tablet, and mobile devices
- **Interactive Elements**: 
  - Drag-and-drop style upload area
  - Hover effects and transitions
  - Loading animations
  - File selection feedback
- **Results Display**: 
  - Large, prominent average score
  - Visual statistics cards
  - Grid layout for extracted marks
  - Summary statistics (total courses, highest/lowest marks)

### **Technical Features**
- **Secure File Handling**: Uploaded files are stored in a dedicated folder
- **Error Handling**: Graceful handling of empty or invalid PDFs
- **Real-time Processing**: Immediate calculation upon upload
- **Template Rendering**: Dynamic HTML generation with Jinja2

## 🛠️ Technology Stack

### **Backend**
- **Flask**: Lightweight web framework
- **pdfplumber**: PDF text extraction library
- **re**: Python regex module for pattern matching
- **os**: File system operations

### **Frontend**
- **HTML5/CSS3**: Semantic markup with modern CSS
- **JavaScript**: Client-side interactivity
- **Font Awesome**: Icon library
- **Google Fonts (Poppins)**: Typography
- **CSS Grid/Flexbox**: Layout systems

### **Dependencies**
```txt
flask==2.3.3
pdfplumber==0.10.2
```

## 📁 Project Structure

```
transcript-analyzer/
│
├── app.py                    # Main Flask application
├── uploads/                  # Uploaded PDF storage
│   └── (user-uploaded-files)
│
├── README.md                 # This documentation
└── requirements.txt          # Python dependencies
```

## 🔧 Installation & Setup

### **1. Prerequisites**
- Python 3.7 or higher
- pip (Python package manager)

### **2. Installation Steps**

```bash
# Clone or create project directory
mkdir transcript-analyzer
cd transcript-analyzer

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install flask pdfplumber

# Run the application
python app.py
```

### **3. Application Access**
Once running, open your browser and navigate to:
```
http://127.0.0.1:5000
```

## 📊 How It Works

### **Processing Pipeline**
1. **Upload Phase**: User selects a PDF transcript file
2. **Extraction Phase**: 
   - PDF is parsed page by page using `pdfplumber`
   - Regex pattern `(\d{2,3})\s+(PASS|FAIL)` identifies marks
   - Only numeric marks are extracted and converted to integers
3. **Calculation Phase**:
   - Sum of all marks is calculated
   - Average is computed (sum / count)
   - Additional statistics are generated
4. **Display Phase**: Results are rendered in the attractive UI

### **Regex Pattern Details**
```python
r'\b(\d{2,3})\b\s+(PASS|FAIL)'
```
- Matches 2-3 digit numbers followed by PASS or FAIL
- Example matches: "85 PASS", "100 FAIL", "67 PASS"
- Ignores other numbers not associated with PASS/FAIL markers

## 🚀 Usage Guide

### **For Users**
1. **Access the Application**: Open the web interface
2. **Upload Transcript**: Click "Choose File" and select your PDF
3. **Calculate Average**: Click "Calculate Average" button
4. **View Results**: 
   - See your average score prominently displayed
   - Review extracted marks in a grid
   - Check statistics (total courses, highest/lowest marks)

### **For Developers**
```python
# To extend functionality:
# 1. Modify extraction pattern in extract_marks_from_pdf()
# 2. Add new calculations in calculate_average()
# 3. Customize UI in HTML_FORM variable
```

## ⚙️ Configuration

### **Environment Variables**
No environment variables required for basic operation.

### **Customizable Settings**
```python
# In app.py, you can modify:
UPLOAD_FOLDER = "uploads"  # Change upload directory
app.run(debug=True)        # Set debug mode
```

### **PDF Pattern Customization**
To adapt to different transcript formats:
```python
# Modify the regex pattern in extract_marks_from_pdf()
found = re.findall(r'YOUR_NEW_PATTERN', text)
```

## 🧪 Testing

### **Sample Test Cases**
1. **Valid Transcript**: PDF with marks in "85 PASS" format
2. **Empty PDF**: File with no extractable marks
3. **Invalid Format**: Non-PDF file upload
4. **Mixed Content**: PDF with both marks and other numbers

### **Expected Outputs**
- Valid transcript: Returns average and marks list
- Empty PDF: Shows "No marks found" message
- Invalid file: Browser prevents upload (PDF only)
- Mixed content: Only extracts matching patterns

## 🔒 Security Considerations

### **File Upload Security**
- **File Type Restriction**: Only accepts `.pdf` files
- **Directory Isolation**: Uploads stored in separate `uploads/` folder
- **Filename Handling**: Uses original filename (consider sanitization for production)

### **Data Privacy**
- **Local Processing**: All processing happens on the server
- **No External API Calls**: No data leaves the application
- **Temporary Storage**: Files remain on server (consider cleanup for production)

## 📈 Performance

### **Optimizations**
- **Streaming PDF Processing**: Processes pages individually
- **Regex Efficiency**: Specific pattern matching minimizes processing
- **Client-side Rendering**: Dynamic updates without full page reloads

### **Limitations**
- **Large PDFs**: Very large transcripts may take longer to process
- **Memory Usage**: PDFs are loaded into memory during processing
- **Pattern Specificity**: Only recognizes specific mark formats

## 🔄 Extending the Application

### **Potential Enhancements**

#### **Feature Additions**
1. **Grade Conversion**: Convert marks to letter grades
2. **GPA Calculation**: Calculate GPA based on institution scale
3. **Multiple File Upload**: Process multiple transcripts at once
4. **Export Results**: Download results as CSV/PDF
5. **Historical Analysis**: Compare multiple transcripts over time

#### **Technical Improvements**
1. **Database Integration**: Store user results and history
2. **User Authentication**: Secure user accounts
3. **API Endpoints**: REST API for programmatic access
4. **Docker Containerization**: Easy deployment
5. **Cloud Storage**: Store files in cloud services (AWS S3, etc.)

#### **UI/UX Enhancements**
1. **Progress Bar**: Show PDF processing progress
2. **Dark Mode**: Toggle between light/dark themes
3. **Charts/Graphs**: Visualize mark distribution
4. **Accessibility**: Improve screen reader support

### **Integration Examples**
```python
# Example: Add GPA calculation
def calculate_gpa(marks):
    gpa_map = {90: 4.0, 80: 3.0, 70: 2.0, 60: 1.0}
    # Custom GPA logic here
    return calculated_gpa

# Example: Add CSV export
from flask import send_file
import csv

@app.route('/export')
def export_results():
    # Generate CSV from marks data
    return send_file('results.csv', as_attachment=True)
```

## 🐛 Troubleshooting

### **Common Issues**

#### **PDF Not Processing**
- **Cause**: PDF uses scanned images (not searchable text)
- **Solution**: Use OCR software to convert to searchable PDF first

#### **No Marks Found**
- **Cause**: Transcript uses different format than expected
- **Solution**: Modify regex pattern to match your transcript format

#### **Application Won't Start**
- **Cause**: Port 5000 already in use
- **Solution**: Change port: `app.run(debug=True, port=5001)`

#### **Import Errors**
- **Cause**: Missing dependencies
- **Solution**: Run `pip install -r requirements.txt`

### **Debug Mode**
Run with debug enabled for detailed error messages:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

## 📚 API Reference

### **Routes**

#### **`GET /`**
- **Description**: Main page with upload form
- **Response**: HTML page with upload interface

#### **`POST /`**
- **Description**: Process uploaded transcript
- **Parameters**: `transcript` (file upload)
- **Response**: HTML page with results

### **Helper Functions**

#### **`extract_marks_from_pdf(file_path)`**
- **Input**: Path to PDF file
- **Output**: List of integer marks
- **Process**: Extracts marks using regex pattern

#### **`calculate_average(marks)`**
- **Input**: List of integer marks
- **Output**: Float average (rounded to 2 decimal places)
- **Process**: Sums marks and divides by count

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature-name`
3. **Make your changes**
4. **Test thoroughly**
5. **Submit a pull request**

### **Coding Standards**
- Follow PEP 8 for Python code
- Use meaningful variable names
- Add comments for complex logic
- Include error handling

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For issues, questions, or suggestions:
1. Check the troubleshooting section
2. Review the code comments
3. Submit an issue on GitHub (if applicable)

## 🎯 Use Cases

### **Educational Institutions**
- Quick grade analysis for advisors
- Batch processing of student transcripts
- Academic performance tracking

### **Students**
- Personal grade monitoring
- Scholarship application preparation
- Academic progress tracking

### **Researchers**
- Academic performance studies
- Grade distribution analysis
- Educational data mining

## 🔮 Future Roadmap

### **Short-term Goals**
- [ ] Add support for more transcript formats
- [ ] Implement session-based result storage
- [ ] Add export functionality (CSV, PDF)

### **Long-term Vision**
- [ ] Machine learning for pattern recognition
- [ ] Multi-language support
- [ ] Mobile application version
- [ ] Cloud-based processing

---

**Note**: This application is designed for educational purposes. Always verify calculated results, especially for official academic purposes.
