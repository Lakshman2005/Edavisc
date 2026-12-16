
# Fix script: Remove \clearpage from within sections and fix empty pages
import re

with open(r'c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\capstone_report.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove all \clearpage commands that appear WITHIN sections
#    (i.e., between sections inside Chapter 2)
#    Strategy: remove any standalone \clearpage line that's NOT preceded by a \chapter command
content = re.sub(r'\n\n\\clearpage\n\n(\\section)', r'\n\n\1', content)
content = re.sub(r'\n\\clearpage\n\n(\\section)', r'\n\n\1', content)

# 2. Remove the empty \listoffigures and \listoftables (no figures/tables in report)
content = content.replace('\\tableofcontents \\listoffigures \\listoftables \\clearpage', 
                          '\\tableofcontents\n\\clearpage')

# 3. Remove \clearpage at end of Ch1 (before Ch2 starts, chapter already does page break)
content = content.replace('\\end{itemize}\n\n\\clearpage\n\n\\chapter{LITERATURE', 
                          '\\end{itemize}\n\n\\chapter{LITERATURE')

# 4. Fix the hidelinks for hyperref to remove red boxes
content = content.replace('\\usepackage{hyperref}', '\\usepackage[hidelinks]{hyperref}')

# 5. Verify remaining \clearpage count
remaining = content.count('\\clearpage')
print(f"Remaining \\clearpage commands: {remaining}")

with open(r'c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\capstone_report.tex', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed! Removed empty pages and cleared red boxes.")
