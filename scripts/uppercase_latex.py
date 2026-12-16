import re

file_path = r'c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\capstone_report_final.tex'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Uppercase captions
def uppercase_caption(match):
    return f'\\caption{{{match.group(1).upper()}}}'

content = re.sub(r'\\caption\{([^}]+)\}', uppercase_caption, content)

# Uppercase sections
def uppercase_section(match):
    return f'\\section{{{match.group(1).upper()}}}'

content = re.sub(r'\\section\{([^}]+)\}', uppercase_section, content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
