import os

def clean_txt(input_path, output_path):
    try:
        with open(input_path, 'r', encoding='utf-16le') as f:
            content = f.read()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Successfully converted {input_path} to {output_path}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    clean_txt(r'c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\finalreport_extracted.txt', 'final_report_utf8.txt')
