import zipfile
import xml.etree.ElementTree as ET

docx_path = 'CSE - MBU22 - Capstone Project Report - Template.docx'

# Extract all text from DOCX
with zipfile.ZipFile(docx_path, 'r') as zip_ref:
    with zip_ref.open('word/document.xml') as f:
        tree = ET.parse(f)
        root = tree.getroot()
        
        # Define namespace
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        
        # Extract all paragraphs
        paragraphs = root.findall('.//w:p', ns)
        
        print(f"Total paragraphs: {len(paragraphs)}\n")
        print("=" * 80)
        print("TEMPLATE STRUCTURE - First 50 Sections:")
        print("=" * 80 + "\n")
        
        for i, para in enumerate(paragraphs):
            # Extract text from paragraph
            texts = []
            for text in para.findall('.//w:t', ns):
                if text.text:
                    texts.append(text.text)
            
            full_text = ''.join(texts).strip()
            
            # Get paragraph style/formatting info
            pPr = para.find('w:pPr', ns)
            style_info = ""
            
            if pPr is not None:
                pStyle = pPr.find('w:pStyle', ns)
                if pStyle is not None:
                    style_val = pStyle.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val')
                    style_info += f"[Style: {style_val}]"
            
            if full_text:
                print(f"{i+1}. {full_text}")
                if style_info:
                    print(f"   {style_info}\n")
