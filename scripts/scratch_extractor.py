import docx
import PyPDF2
import sys
import json

def extract_docx(file_path):
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_pdf(file_path):
    text = ""
    with open(file_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    return text

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python script.py <docx_path> <pdf_path>")
        sys.exit(1)
    
    docx_text = extract_docx(sys.argv[1])
    pdf_text = extract_pdf(sys.argv[2])
    
    with open('extracted_docx.txt', 'w', encoding='utf-8') as f:
        f.write(docx_text)
        
    with open('extracted_pdf.txt', 'w', encoding='utf-8') as f:
        f.write(pdf_text)
    
    print("Extraction successful.")
