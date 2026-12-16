import zipfile
import xml.etree.ElementTree as ET

def extract_docx_structure(docx_path):
    """Extract complete structure from DOCX template"""
    sections = {}
    current_section = "Introduction"
    section_content = []
    
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        with zip_ref.open('word/document.xml') as f:
            tree = ET.parse(f)
            root = tree.getroot()
            
            ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            paragraphs = root.findall('.//w:p', ns)
            
            for para in paragraphs:
                texts = []
                for text in para.findall('.//w:t', ns):
                    if text.text:
                        texts.append(text.text)
                
                full_text = ''.join(texts).strip()
                
                if full_text:
                    section_content.append(full_text)
    
    return section_content

def create_latex_report(template_content, output_path):
    """Create LaTeX report with template structure"""
    
    latex_template = r"""
\documentclass[10pt,a4paper,oneside]{report}
\usepackage{fontspec}
\setmainfont{Verdana}
\usepackage[left=1.3in,right=1in,top=1in,bottom=1in]{geometry}
\usepackage{setspace}
\onehalfspacing
\usepackage{titlesec}
\usepackage{fancyhdr}
\usepackage{graphicx}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{booktabs}
\usepackage{float}
\usepackage{cite}
\usepackage{listings}
\usepackage{xcolor}
\usepackage[hidelinks]{hyperref}
\usepackage{caption}
\usepackage{multirow}
\usepackage{tikz}
\usepackage{pgfplots}
\usepackage{enumitem}
\usepackage{placeins}

\definecolor{mbured}{HTML}{C00000}
\pgfplotsset{compat=1.18}

% Heading formatting
\titleformat{\chapter}[display]
  {\normalfont\fontsize{14pt}{16.8pt}\bfseries\centering}
  {\chaptertitlename\ \thechapter}{12pt}{}
\titlespacing*{\chapter}{0pt}{12pt}{6pt}

\titleformat{\section}
  {\normalfont\fontsize{12pt}{14.4pt}\bfseries}
  {\thesection}{1em}{}
\titlespacing*{\section}{0pt}{12pt}{6pt}

% Headers and footers
\pagestyle{fancy}
\fancyhf{}
\fancyhead[R]{\nouppercase{\leftmark}}
\fancyfoot[L]{Dept. of CSE}
\fancyfoot[R]{\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0pt}

\setlength{\parindent}{0.2in}
\setlength{\parskip}{6pt}

\begin{document}

%=============================================================
% TITLE PAGE
%=============================================================
\begin{titlepage}
    \centering
    \vspace*{1cm}
    \includegraphics[width=6cm]{mbu_logo.png}\\[0.8cm]
    {\fontsize{16pt}{19.2pt}\bfseries MOHAN BABU UNIVERSITY \par}
    {\fontsize{11pt}{13.2pt}\mdseries DREAM. BELIEVE. ACHIEVE \par}
    \vspace{1.5cm}
    \hrule
    \vspace{1cm}
    {\fontsize{14pt}{16.8pt}\bfseries CAPSTONE PROJECT REPORT \par}
    \vspace{0.8cm}
    {\fontsize{14pt}{16.8pt}\bfseries Title of the Project \par}
    \vspace{0.5cm}
    \hrule
    \vfill
    {\fontsize{12pt}{14.4pt} Submitted by \par}
    \vspace{0.4cm}
    \begin{tabular}{ll}
        {\bfseries Name of Student1} & (22102A04XXXX) \\
        {\bfseries Name of Student2} & (22102A04XXXX) \\
        {\bfseries Name of Student3} & (22102A04XXXX) \\
        {\bfseries Name of Student4} & (22102A04XXXX)
    \end{tabular}
    \par
    \vfill
    {\fontsize{12pt}{14.4pt}\bfseries Under the Esteemed Supervision of \par}
    \vspace{0.3cm}
    {\fontsize{12pt}{14.4pt}\bfseries Name of Faculty Supervisor \par}
    {\fontsize{12pt}{14.4pt} Designation \par}
    {\fontsize{12pt}{14.4pt} Department of CSE \par}
    \vfill
    {\fontsize{12pt}{14.4pt}\bfseries DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING \par}
    {\fontsize{12pt}{14.4pt}\bfseries SCHOOL OF COMPUTING \par}
    \vspace{0.3cm}
    {\fontsize{12pt}{14.4pt}\bfseries MOHAN BABU UNIVERSITY \par}
    {\fontsize{12pt}{14.4pt} Sree Sainath Nagar, Tirupati – 517 102 \par}
    \vspace{0.3cm}
    {\fontsize{12pt}{14.4pt}\bfseries 2025 – 2026 \par}
\end{titlepage}

\newpage
\pagenumbering{roman}

%=============================================================
% CERTIFICATE PAGE
%=============================================================
\thispagestyle{empty}
\vspace*{2cm}
\begin{center}
    {\fontsize{14pt}{16.8pt}\bfseries CERTIFICATE \par}
\end{center}
\vspace{1.5cm}

This is to certify that the Capstone Project report titled ``\textbf{Title of the Project}'' is the Bonafide work done by

\vspace{0.5cm}
\begin{center}
    \begin{tabular}{ll}
        Name of Student1 & 22102A04XXXX \\
        Name of Student2 & 22102A04XXXX \\
        Name of Student3 & 22102A04XXXX \\
        Name of Student4 & 22102A04XXXX
    \end{tabular}
\end{center}

\noindent in the Department of Computer Science and Engineering, and submitted to Mohan Babu University, Tirupati in partial fulfilment of the requirements for the award of the degree of Bachelor of Technology in Computer Science and Engineering during the academic year 2025-2026.

\vspace{0.8cm}
This is work has been carried out under my guidance and supervision.

The results embodied in this project report have not been submitted in any University or Organization for the award of any degree or diploma.

\vspace{1.5cm}

\begin{tabular}{ll}
    \textbf{Supervisor:} & \textbf{Head:} \\
    & \\
    Name of Faculty Supervisor & Dr. G. Sunitha \\
    Designation & Professor \& Head \\
    Dept. of CSE & Dept. of CSE \\
\end{tabular}

\vspace{1.5cm}

\begin{tabular}{ll}
    INTERNAL EXAMINER & EXTERNAL EXAMINER \\
    & \\
    & \\
    & \\
    & 
\end{tabular}

\newpage

%=============================================================
% ACKNOWLEDGEMENT
%=============================================================
\thispagestyle{plain}
\vspace*{1cm}
\begin{center}
    {\fontsize{14pt}{16.8pt}\bfseries ACKNOWLEDGEMENT \par}
\end{center}
\vspace{1cm}

We are extremely thankful to our beloved Chancellor, Dr. M. Mohan Babu garu, for his inspiration and unwavering commitment to academic growth and student development.

We express sincere gratitude to our Pro-Chancellor, Sri Vishnu Manchu garu, his constant encouragement and visionary leadership in fostering a culture of learning and excellence.

We express sincere gratitude to our Honorable Vice-Chancellor, Prof. Nagaraj Ramrao garu, for his valuable guidance, encouragement, and continuous support in all academic endeavours.

We are highly indebted to Dr. Babu Devasenapathy, Dean-School of Engineering \& Computing for his valuable support and guidance in all the academic matters.

We are deeply obliged to Dr. G. Sunitha, Professor \& Head, Department of CSE, for her motivation, insightful guidance, and persistent encouragement.

We would like to extend heartfelt thanks to the supervisor, Name of Faculty Supervisor, Designation, Department of CSE, for the consistent support, insightful guidance, and constructive feedback provided during the project work.

\vspace{1.5cm}

\begin{center}
    \begin{tabular}{ll}
        Name of Student1 & 22102A04XXXX \\
        Name of Student2 & 22102A04XXXX \\
        Name of Student3 & 22102A04XXXX \\
        Name of Student4 & 22102A04XXXX
    \end{tabular}
\end{center}

\newpage

%=============================================================
% DECLARATION
%=============================================================
\thispagestyle{plain}
\vspace*{1cm}
\begin{center}
    {\fontsize{14pt}{16.8pt}\bfseries DECLARATION \par}
\end{center}
\vspace{1cm}

We hereby declare that this capstone project report titled ``\textbf{Title of the Project}'' is a genuine project work carried out by us, in B.Tech. (Computer Science and Engineering) degree course of Mohan Babu University, Tirupati and has not been submitted to any other course or University for the award of any degree by us.

\vspace{1.5cm}

\begin{center}
    \begin{tabular}{ll}
        Name of Student1 & 22102A04XXXX \\
        Name of Student2 & 22102A04XXXX \\
        Name of Student3 & 22102A04XXXX \\
        Name of Student4 & 22102A04XXXX
    \end{tabular}
\end{center}

\newpage

%=============================================================
% VISION AND MISSION
%=============================================================
\thispagestyle{plain}
\vspace*{1cm}

\section*{Vision}
To be a globally respected institution with an innovative and entrepreneurial culture that offers transformative education to advance sustainability and societal good.

\section*{Mission}
\begin{itemize}
    \item Develop industry-focused professionals with a global perspective.
    \item Offer academic programs that provide transformative learning experience founded on the spirit of curiosity, innovation, and integrity.
    \item Create confluence of research, innovation, and ideation to bring about sustainable and socially relevant enterprises.
    \item Uphold high standards of professional ethics leading to harmonious relationship with environment and society.
\end{itemize}

\section*{SCHOOL OF COMPUTING}

\subsection*{Vision}
To lead the advancement of computer science research and education that has real-world impact and to push the frontiers of innovation in the field.

\subsection*{Mission}
\begin{itemize}
    \item Instil within our students fundamental computing knowledge, a broad set of skills, and an inquisitive attitude to create innovative solutions to serve industry and community.
    \item Provide an experience par excellence with our state-of-the-art research, innovation, and incubation ecosystem to realise our learners' fullest potential.
    \item Impart continued education and research support to working professionals in the computing domain to enhance their expertise in the cutting-edge technologies.
    \item Inculcate among the computing engineers of tomorrow with a spirit to solve societal challenges.
\end{itemize}

\section*{DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING}

\subsection*{Vision}
To become a Centre of Excellence in Computer Science and its emerging areas by imparting high quality education through teaching, training and research.

\subsection*{Mission}
\begin{itemize}
    \item Imparting quality education in Computer Science and Engineering and emerging areas of IT industry by disseminating knowledge through contemporary curriculum, competent faculty and effective teaching-learning methodologies.
    \item Nurture research, innovation and entrepreneurial skills among faculty and students to contribute to the needs of industry and society.
    \item Inculcate professional attitude, ethical and social responsibilities for prospective and promising engineering profession.
    \item Encourage students to engage in life-long learning by creating awareness of the contemporary developments in Computer Science and Engineering and its emerging areas.
\end{itemize}

\newpage

%=============================================================
% PROGRAM INFORMATION
%=============================================================
\section*{B.Tech. Computer Science and Engineering}

\subsection*{PROGRAM EDUCATIONAL OBJECTIVES}
After few years of graduation, the graduates of B.Tech. CSE will be:

\begin{itemize}
    \item Pursuing higher studies in core, specialized or allied areas of Computer Science, or Management.
    \item Employed in reputed Computer and I.T organizations or Government to have a globally competent professional career in Computer Science and Engineering domain or be successful Entrepreneurs.
    \item Able to demonstrate effective communication, engage in teamwork, exhibit leadership skills and ethical attitude, and achieve professional advancement through continuing education.
\end{itemize}

\subsection*{PROGRAM OUTCOMES}
On successful completion of the Program, the graduates of B.Tech. CSE Program will be able to:

\begin{enumerate}
    \item \textbf{Engineering Knowledge:} Apply the knowledge of mathematics, science, engineering fundamentals, and an engineering specialization to the solution of complex engineering problems.
    \item \textbf{Problem Analysis:} Identify, formulate, review research literature, and analyze complex engineering problems reaching substantiated conclusions using first principles of mathematics, natural sciences, and engineering sciences.
    \item \textbf{Design/Development of Solutions:} Design solutions for complex engineering problems and design system components or processes that meet the specified needs with appropriate consideration for the public health and safety, and the cultural, societal, and environmental considerations.
    \item \textbf{Conduct Investigations of Complex Problems:} Use research-based knowledge and research methods including design of experiments, analysis and interpretation of data, and synthesis of the information to provide valid conclusions.
    \item \textbf{Modern Tool Usage:} Create, select, and apply appropriate techniques, resources, and modern engineering and IT tools including prediction and modeling to complex engineering activities with an understanding of the limitations.
    \item \textbf{The Engineer and Society:} Apply reasoning informed by the contextual knowledge to assess societal, health, safety, legal and cultural issues and the consequent responsibilities relevant to the professional engineering practice.
    \item \textbf{Environment and Sustainability:} Understand the impact of the professional engineering solutions in societal and environmental contexts, and demonstrate the knowledge of, and need for sustainable development.
    \item \textbf{Ethics:} Apply ethical principles and commit to professional ethics and responsibilities and norms of the engineering practice.
    \item \textbf{Individual and Team Work:} Function effectively as an individual, and as a member or leader in diverse teams, and in multidisciplinary settings.
    \item \textbf{Communication:} Communicate effectively on complex engineering activities with the engineering community and with society at large, such as, being able to comprehend and write effective reports and design documentation, make effective presentations, and give and receive clear instructions.
    \item \textbf{Project Management and Finance:} Demonstrate knowledge and understanding of the engineering and management principles and apply these to one's own work, as a member and leader in a team, to manage projects and in multidisciplinary environments.
    \item \textbf{Life-long Learning:} Recognize the need for, and have the preparation and ability to engage in independent and life-long learning in the broadest context of technological change.
\end{enumerate}

\subsection*{PROGRAM SPECIFIC OUTCOMES}
On successful completion of the Program, the graduates of B. Tech. (CSE) program will be able to:

\begin{enumerate}
    \item \textbf{PSO1:} Apply knowledge of computer science engineering, Use modern tools, techniques and technologies for efficient design and development of computer-based systems for complex engineering problems.
    \item \textbf{PSO2:} Design and deploy networked systems using standards and principles, evaluate security measures for complex networks, apply procedures and tools to solve networking issues.
    \item \textbf{PSO3:} Develop intelligent systems by applying adaptive algorithms and methodologies for solving problems from inter-disciplinary domains.
    \item \textbf{PSO4:} Apply suitable models, tools and techniques to perform data analytics for effective decision making.
\end{enumerate}

\newpage

%=============================================================
% COURSE DETAILS
%=============================================================
\section*{Course Details}

\begin{center}
\begin{tabular}{|l|l|c|c|c|c|c|}
\hline
\textbf{Course Code} & \textbf{Course Title} & \textbf{L} & \textbf{T} & \textbf{P} & \textbf{S} & \textbf{C} \\
\hline
22CS108001 & Capstone Project & - & - & - & - & 10 \\
\hline
\end{tabular}
\end{center}

\subsection*{COURSE OUTCOMES}
After successful completion of this course, the students will be able to:

\begin{enumerate}
    \item \textbf{CO1:} Create/Design computer science engineering systems or processes to solve complex computer science engineering and allied problems using appropriate tools and techniques following relevant standards, codes, policies, regulations and latest developments.
    \item \textbf{CO2:} Consider society, health, safety, environment, sustainability, economics and project management in solving complex computer science engineering and allied problems.
    \item \textbf{CO3:} Perform individually or in a team besides communicating effectively in written, oral and graphical forms on computer science engineering systems or processes.
\end{enumerate}

\subsection*{CO-PO-PSO Mapping Table}

\begin{center}
\begin{tabular}{|l|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|c|}
\hline
\textbf{CO} & \multicolumn{12}{c|}{\textbf{Program Outcomes}} & \multicolumn{4}{c|}{\textbf{PSO}} \\
\hline
& PO1 & PO2 & PO3 & PO4 & PO5 & PO6 & PO7 & PO8 & PO9 & PO10 & PO11 & PO12 & PSO1 & PSO2 & PSO3 & PSO4 \\
\hline
CO1 & 3 & 3 & 3 & 3 & 3 & & & 3 & & & & 3 & & & & \\
\hline
CO2 & & & & & & & & & & & & & 3 & 3 & & 3 \\
\hline
CO3 & & & & & & & & & 3 & 3 & & & & & & \\
\hline
\end{tabular}
\end{center}

\noindent Correlation Level: 3-High; 2-Medium; 1-Low

\newpage

%=============================================================
% TABLE OF CONTENTS
%=============================================================
\pagenumbering{arabic}
\tableofcontents
\newpage

%=============================================================
% ABSTRACT
%=============================================================
\section*{ABSTRACT}
\addcontentsline{toc}{section}{Abstract}

All the text should be in font: verdana, font size: 10, justified with 1.5 line spacing

Write your abstract here...

\newpage

%=============================================================
% LIST OF ACRONYMS
%=============================================================
\section*{LIST OF ACRONYMS}
\addcontentsline{toc}{section}{List of Acronyms}

\begin{center}
\begin{tabular}{|l|p{8cm}|}
\hline
\textbf{Acronym} & \textbf{Definition} \\
\hline
App-DDoS & Application-Distributed Denial-of-Service \\
\hline
AI & Artificial Intelligence \\
\hline
\end{tabular}
\end{center}

\newpage

%=============================================================
% LIST OF FIGURES
%=============================================================
\section*{LIST OF FIGURES}
\addcontentsline{toc}{section}{List of Figures}

\begin{center}
\begin{tabular}{|l|p{6cm}|c|}
\hline
\textbf{Figure No.} & \textbf{Description} & \textbf{Page No.} \\
\hline
1.1 & General Architecture of Network-based Intrusion Detection System (NIDS) & 7 \\
\hline
1.2 & Key Components of Network-based Intrusion Detection System (NIDS) & 8 \\
\hline
\end{tabular}
\end{center}

\newpage

%=============================================================
% LIST OF TABLES
%=============================================================
\section*{LIST OF TABLES}
\addcontentsline{toc}{section}{List of Tables}

\begin{center}
\begin{tabular}{|l|p{6cm}|c|}
\hline
\textbf{Table No.} & \textbf{Description} & \textbf{Page No.} \\
\hline
5.1 & Details of LLDOS 2.0.2 Dataset & 99 \\
\hline
5.2 & Experimental Data Used to Determine the Values of the Metrics & 100 \\
\hline
\end{tabular}
\end{center}

\newpage

%=============================================================
% CHAPTER 1: INTRODUCTION
%=============================================================
\chapter{INTRODUCTION}

\section{Introduction}
Write your introduction content here...

\section{Problem Statement}
Write your problem statement here...

\section{Objectives}
Write your objectives here...

\section{Scope}
Write your scope here...

\section{Applications}
Write your applications here...

\section{Limitations}
Write your limitations here...

%=============================================================
% CHAPTER 2: LITERATURE SURVEY
%=============================================================
\chapter{LITERATURE SURVEY}

\section{Literature Survey}
Write your literature survey content here...

\section{Related Works}
Write your related works here...

%=============================================================
% CHAPTER 3: ANALYSIS & DESIGN
%=============================================================
\chapter{ANALYSIS \& DESIGN}

\section{System Analysis}
Write your system analysis here...

\section{System Design}
Write your system design here...

%=============================================================
% CHAPTER 4: IMPLEMENTATION
%=============================================================
\chapter{IMPLEMENTATION}

\section{Implementation Approach}
Write your implementation approach here...

\section{Technology Stack}
Write your technology stack here...

%=============================================================
% CHAPTER 5: EXECUTION PROCEDURE AND TESTING
%=============================================================
\chapter{EXECUTION PROCEDURE AND TESTING}

\section{Execution Procedure}
Write your execution procedure here...

\section{Testing}
Write your testing details here...

%=============================================================
% CHAPTER 6: RESULTS & PERFORMANCE EVALUATION
%=============================================================
\chapter{RESULTS \& PERFORMANCE EVALUATION}

\section{Results}
Write your results here...

\section{Performance Evaluation}
Write your performance evaluation here...

%=============================================================
% CHAPTER 7: CONCLUSIONS AND FUTURE WORK
%=============================================================
\chapter{CONCLUSIONS AND FUTURE WORK}

\section{Conclusions}
Write your conclusions here...

\section{Future Work}
Write your future work here...

%=============================================================
% APPENDIX
%=============================================================
\appendix
\chapter{SAMPLE PROGRAM CODE}

Write your sample program code here...

%=============================================================
% REFERENCES
%=============================================================
\begin{thebibliography}{99}

\bibitem{ref1} Sample reference 1

\bibitem{ref2} Sample reference 2

\end{thebibliography}

%=============================================================
% RESEARCH PAPERS PUBLISHED
%=============================================================
\newpage
\section*{RESEARCH PAPERS PUBLISHED}
\addcontentsline{toc}{section}{Research Papers Published}

(Remove if not published)

\end{document}
"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(latex_template)
    
    print(f"✓ Report template created successfully: {output_path}")
    print("\nTemplate Structure:")
    print("=" * 70)
    print("1. Title Page with project information")
    print("2. Certificate Page")
    print("3. Acknowledgement Page")
    print("4. Declaration Page")
    print("5. Vision & Mission statements")
    print("6. School of Computing information")
    print("7. Department information")
    print("8. Program Educational Objectives (PEO)")
    print("9. Program Outcomes (PO)")
    print("10. Program Specific Outcomes (PSO)")
    print("11. Course Details & CO-PO-PSO Mapping")
    print("12. Table of Contents")
    print("13. Abstract")
    print("14. List of Acronyms")
    print("15. List of Figures")
    print("16. List of Tables")
    print("17. Chapter 1: Introduction")
    print("18. Chapter 2: Literature Survey")
    print("19. Chapter 3: Analysis & Design")
    print("20. Chapter 4: Implementation")
    print("21. Chapter 5: Execution Procedure and Testing")
    print("22. Chapter 6: Results & Performance Evaluation")
    print("23. Chapter 7: Conclusions and Future Work")
    print("24. Appendix")
    print("25. References")
    print("26. Research Papers Published")
    print("=" * 70)
    print("\nAll placeholder text marked with 'Write your... here'")
    print("Replace these with your actual content.")

# Main execution
if __name__ == "__main__":
    docx_template = "CSE - MBU22 - Capstone Project Report - Template.docx"
    output_latex = "capstone_report_formatted.tex"
    
    template_content = extract_docx_structure(docx_template)
    create_latex_report(template_content, output_latex)
