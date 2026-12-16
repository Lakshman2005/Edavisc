import subprocess
import os

TEX_FILE = "final_report_submission_full.tex"

def compile():
    # Move to the report directory
    os.chdir(os.path.join(os.path.dirname(__file__), "..", "report"))
    print(f"Compiling {TEX_FILE} using xelatex in {os.getcwd()}...")
    try:
        # Run xelatex twice to resolve TOC/references
        for i in range(2):
            print(f"Pass {i+1}...")
            result = subprocess.run(["xelatex", "-interaction=nonstopmode", TEX_FILE], 
                                     capture_output=True, text=True, encoding="utf-8", errors="ignore")
            if result.returncode != 0:
                print("Error during compilation:")
                if result.stdout:
                    print(result.stdout[-1000:]) 
                if result.stderr:
                    print(result.stderr[-1000:])
                return
        print("Compilation successful! final_report_submission_full.pdf generated.")
    except FileNotFoundError:
        print("Error: xelatex not found. Please ensure TeX Live or MiKTeX is installed and added to PATH.")

if __name__ == "__main__":
    compile()
