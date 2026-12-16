
import docx
import re

def get_text_after(doc, heading_text):
    capturing = False
    content = []
    for p in doc.paragraphs:
        if heading_text.upper() in p.text.upper() and (p.style.name.startswith('Heading') or p.text.strip().isupper()):
            capturing = True
            content.append(f"\n\section*{{{p.text.strip()}}}")
            continue
        if capturing:
            if p.style.name.startswith('Heading') and heading_text.upper() not in p.text.upper():
                # Check if it's a new main heading
                if p.style.name in ['Heading 1', 'Heading 2']:
                    break
            content.append(p.text.strip())
    return "\n".join(content)

doc = docx.Document(r'c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\finalreport.docx')

# Extract specific sections
sections = {
    "vision_mission": get_text_after(doc, "Vision"),
    "peo_po_pso": get_text_after(doc, "PROGRAM EDUCATIONAL OBJECTIVES"),
    "mapping": get_text_after(doc, "CO-PO-PSO Mapping Table"),
    "intro": get_text_after(doc, "CHAPTER 1 INTRODUCTION"),
    "analysis": get_text_after(doc, "CHAPTER 3"),
    "implementation": get_text_after(doc, "CHAPTER 4"),
    "testing": get_text_after(doc, "CHAPTER 5"),
    "results": get_text_after(doc, "CHAPTER 6"),
    "conclusion": get_text_after(doc, "CHAPTER 7"),
    "code_snippets": get_text_after(doc, "CODE SNIPPET")
}

with open(r'c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\docx_full_content.txt', 'w', encoding='utf-8') as f:
    for key, value in sections.items():
        f.write(f"--- {key} ---\n{value}\n\n")

print("Content extracted.")
