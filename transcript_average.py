import pdfplumber
import re

def extract_marks_from_pdf(file_path):
    marks = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            # Regex finds numbers followed by 'PASS' or 'FAIL' or standalone marks
            found = re.findall(r'\b(\d{2,3})\b\s+(PASS|FAIL)', text)
            for mark, status in found:
                if mark.isdigit():
                    marks.append(int(mark))
    return marks

def calculate_average(marks):
    if not marks:
        return 0
    return round(sum(marks) / len(marks), 2)

if __name__ == "__main__":
    # Update with your actual file path
    transcript_file = "RP_MPUMUNI_02Academic_Transcript_IEnabler.pdf"
    marks = extract_marks_from_pdf(transcript_file)
    average = calculate_average(marks)
    print(f"Extracted marks: {marks}")
    print(f"Transcript average: {average}")
