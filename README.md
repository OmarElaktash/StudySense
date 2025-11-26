
# StudySense

StudySense is a small NLP-style tool that turns your own notes into quick
revision questions.

You paste lecture notes or upload a `.txt` file, and StudySense:
- splits the text into rough sentences,
- extracts frequent content words as key terms,
- builds simple fill-in-the-blank questions where those terms are blanked out.

## Getting started

1. Clone the repository:
   git clone https://github.com/<your-username>/studysense.git
   cd studysense

2. Optional: create a virtual environment
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate

3. Install dependencies:
   pip install -r requirements.txt

4. Run the app:
   streamlit run app.py
