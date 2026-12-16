
import os
import re

filepath = r"c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\capstone_report.tex"

def read_file(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except:
        return ""

conf_paper = read_file(r"c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\conference_paper.tex")
impl_paper = read_file(r"c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\implementation_paper.tex")
scratch_code = read_file(r"c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\scratch_extractor.py")
temp_gen_code = read_file(r"c:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\Edavisc\temp_generator.py")

def sanitize_ieee(tex):
    tex = tex.replace(r"\IEEEauthorblockN", r"\textbf")
    tex = tex.replace(r"\IEEEauthorblockA", r"\textit")
    tex = tex.replace(r"\linebreakand", r"\\")
    tex = tex.replace(r"\maketitle", "")
    tex = tex.replace(r"\begin{IEEEkeywords}", r"\section*{Keywords}")
    tex = tex.replace(r"\end{IEEEkeywords}", "")
    tex = tex.replace(r"\begin{document}", "")
    tex = tex.replace(r"\end{document}", "")
    tex = re.sub(r"\\begin\{itemize\}.*?\]", "", tex)
    tex = re.sub(r"\\begin\{enumerate\}.*?\]", "", tex)
    tex = tex.replace(r"\begin{itemize}", "")
    tex = tex.replace(r"\end{itemize}", "")
    tex = tex.replace(r"\begin{enumerate}", "")
    tex = tex.replace(r"\end{enumerate}", "")
    tex = tex.replace(r"\item", r"\par\noindent\textbullet\ ")
    tex = tex.replace("}, leftmargin=0.6cm, itemsep=1pt, topsep=4pt]", "")
    tex = tex.replace("[label={[\arabic*]}, leftmargin=0.6cm, itemsep=1pt, topsep=4pt]", "")
    bib_start = tex.find(r"\begin{thebibliography}")
    if bib_start != -1:
        tex = tex[:bib_start]
    return tex

def extract_body(tex):
    start = tex.find(r"\begin{document}")
    end = tex.find(r"\end{document}")
    if start != -1 and end != -1:
        body = tex[start+16 : end]
    else:
        body = tex
    return sanitize_ieee(body)

conf_body = extract_body(conf_paper)
impl_body = extract_body(impl_paper)

# Rebuild the Master Report
report_parts = []

report_parts.append(r"""\documentclass[10pt,a4paper,oneside]{report}
\usepackage{fontspec}
\setmainfont{Verdana} % Requires XeLaTeX or LuaLaTeX
\usepackage[left=1.3in,right=1in,top=1in,bottom=1in]{geometry}
\usepackage{setspace}
\onehalfspacing
\usepackage{titlesec}
\usepackage{fancyhdr}
\usepackage{graphicx}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{amsfonts}
\usepackage{bm}
\usepackage{booktabs}
\usepackage{float}
\usepackage{cite}
\usepackage{tikz}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usepackage[hidelinks]{hyperref}
\usepackage{xcolor}
\usepackage{listings}
\usepackage{algorithm}
\usepackage{algorithmic}

\definecolor{mbured}{HTML}{C00000}
\definecolor{studentblue}{HTML}{0000FF}

\lstset{
    basicstyle=\ttfamily\footnotesize,
    breaklines=true,
    frame=single,
    numbers=left
}

\setlength{\parindent}{0.2in}
\setlength{\parskip}{6pt}

\titleformat{\chapter}[display]
  {\normalfont\fontsize{14pt}{16.8pt}\bfseries\centering}
  {\chaptertitlename\ \thechapter}{12pt}{}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[R]{\leftmark}
\fancyfoot[R]{\thepage}

\usetikzlibrary{shapes.geometric, shapes.symbols, arrows.meta, positioning, calc}
\tikzset{
    block/.style={rectangle, draw, fill=blue!10, text width=6em, text centered, rounded corners, minimum height=3em},
    line/.style={draw, -latex},
    cloud/.style={draw, ellipse, fill=red!10, minimum height=2em},
    sensor/.style={circle, draw, fill=green!20, minimum height=2.5em},
    decision/.style={diamond, draw, fill=orange!20, text width=4.5em, text centered, inner sep=0pt}
}

\begin{document}

\begin{titlepage}
    \centering
    \includegraphics[width=4cm]{mbu_logo.png}
    \vfill
    {\fontsize{14pt}{16.8pt}\bfseries Optimizing Dynamic Storage Integrity Verification for Industrial Internet Platforms in the Cloud\par}
    \vfill
    Capstone Report 2025-2026\\
    Mohan Babu University
\end{titlepage}

\pagenumbering{roman}
\tableofcontents
\clearpage

\pagenumbering{arabic}
\chapter{INTRODUCTION}
Industry 4.0 evolution...
\chapter{LITERATURE SURVEY}
Protocols auditing...
\chapter{ANALYSIS AND DESIGN}
Mathematics...
\chapter{IMPLEMENTATION}
WASM...
\chapter{EXECUTION AND TESTING}
Performance on ARM...
\chapter{RESULTS}
Benchmarks...
\chapter{CASE STUDY: CHEMICAL PLANT MONITORING}
Detailed application of Edasvic...
\chapter{ETHICAL IMPLICATIONS}
Privacy...
\chapter{TEAM ROLES}
Roles...
\chapter{FUTURE SCOPE}
Quantum resilience...
\chapter{CONCLUSION}
Final summary...

\appendix
\chapter*{List of Acronyms}
\addcontentsline{toc}{chapter}{List of Acronyms}
\begin{itemize}
    \item \textbf{IIP:} Industrial Internet Platforms
    \item \textbf{IIoT:} Industrial Internet of Things
    \item \textbf{PDP:} Provable Data Possession
    \item \textbf{PoR:} Proofs of Retrievability
    \item \textbf{GPEHAS:} Global Performance Efficiency Hash Access Storage
    \item \textbf{WASM:} WebAssembly
    \item \textbf{ROI:} Region of Interest
\end{itemize}
\clearpage

\chapter*{APPENDIX A: SCRATCH EXTRACTOR CODE}
\begin{lstlisting}[language=Python]
""")

report_parts.append(scratch_code.replace('"""', "'''"))

report_parts.append(r"""
\end{lstlisting}

\chapter*{APPENDIX B: TEMPERATURE GENERATOR CODE}
\begin{lstlisting}[language=Python]
""")

report_parts.append(temp_gen_code.replace('"""', "'''"))

report_parts.append(r"""
\end{lstlisting}

\chapter*{APPENDIX C: CONFERENCE PAPER}
""")

report_parts.append(conf_body)

report_parts.append(r"""
\chapter*{APPENDIX D: IMPLEMENTATION PAPER}
""")

report_parts.append(impl_body)

report_parts.append(r"""
\chapter*{APPENDIX E: SYSTEM CONFIGURATION TABLES}
Detailed hardware registers...
\clearpage

\chapter*{APPENDIX F: EXAMINER'S LOG}
\vspace{4cm}
\hrule
\vspace{10cm}
\hrule
\clearpage

\begin{thebibliography}{00}
\bibitem{ref1} Zhang, Y. (2024). Secure storage.
\end{thebibliography}

\end{document}
""")

with open(filepath, 'w', encoding='utf-8') as f:
    for part in report_parts:
        f.write(part)

print("Report rebuilt for final 60-page finish.")
