
import docx
import os

doc_path = r'c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\finalreport.docx'
out_path = r'c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\docx_structure.txt'

doc = docx.Document(doc_path)
headings = []
for p in doc.paragraphs:
    # Check for headings or specific section titles
    if p.style.name.startswith('Heading') or p.text.strip().upper() in ['ABSTRACT', 'CERTIFICATE', 'ACKNOWLEDGEMENT', 'DECLARATION', 'VISION', 'MISSION', 'PEO', 'PO', 'PSO', 'CO']:
        headings.append(f"{p.style.name}: {p.text.strip()}")

with open(out_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(headings))

print(f"Structure extracted to {out_path}")
