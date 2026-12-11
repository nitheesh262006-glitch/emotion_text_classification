AI COURSE & COLLEGE FINDER CHATBOT
=================================

PROJECT GOAL
------------
A lightweight Python chatbot that searches a college/course CSV dataset and
returns relevant matches. It uses TF-IDF by default to keep CPU and RAM usage
low. An optional Hugging Face MiniLM embedding mode is included.

IMPORTANT DATA NOTE
-------------------
The colleges in data/colleges.csv are fictional demonstration entries.
Replace them with verified information before showing this project as a real
college finder. Confirm course names, approvals, fees, eligibility and dates
with official college/university sources.

1. HARDWARE AND SOFTWARE
------------------------
Recommended starting point:
- 64-bit Windows, Linux or macOS
- 2 GB RAM target (close all unnecessary applications while testing)
- Python 3.10 or 3.11
- VS Code
- Git
- Internet connection for installing packages and downloading the optional
  Hugging Face model

The default TF-IDF mode is the safest option for a strict 2 GB RAM machine.
The optional MiniLM model is compact, but PyTorch and other runtime libraries
can increase total memory use. Measure actual usage on your computer.

2. CHECK YOUR SETUP
-------------------
Open Terminal / PowerShell and run:

    python --version
    pip --version
    git --version

If the python command is unavailable, try:

    py --version

Install Python and Git from their official websites if needed. During Windows
Python installation, enable "Add Python to PATH".

Install VS Code, then open this project folder using:
    code .

If the code command is unavailable, open VS Code and choose File > Open Folder.

3. CREATE A VIRTUAL ENVIRONMENT
-------------------------------
Windows PowerShell:

    py -3.11 -m venv .venv
    .venv\Scripts\Activate.ps1

If PowerShell blocks activation, use Command Prompt:

    .venv\Scripts\activate.bat

macOS / Linux:

    python3 -m venv .venv
    source .venv/bin/activate

Upgrade pip:

    python -m pip install --upgrade pip

4. INSTALL THE LIGHTWEIGHT DEPENDENCIES
---------------------------------------
With the virtual environment activated:

    pip install -r requirements.txt

This installs Streamlit for the interface, pandas for CSV data, and
scikit-learn for lightweight text matching.

5. RUN THE FIRST VERSION
------------------------
From the project root folder:

    streamlit run app.py

A local browser tab should open. If it does not, copy the local URL printed
in the terminal into your browser.

Try:
- "I completed 12th and want to study artificial intelligence"
- "Find computer science courses in Tamil Nadu"
- "I want a diploma in computer engineering"

Use the sidebar to filter by city/state and course level.

6. UNDERSTAND THE AI SEARCH
---------------------------
Default mode:
- TF-IDF converts course/college text into numerical word-weight vectors.
- Cosine similarity compares the question with each dataset row.
- The app displays the closest matches.

This is information retrieval, not a free-form generative LLM. It is
deliberately chosen to keep the first version small and predictable.

7. OPTIONAL: USE HUGGING FACE MINI LM
-------------------------------------
After the TF-IDF version works, you can try the compact Hugging Face
sentence-transformers model.

Install optional dependencies:

    pip install -r requirements-hf.txt

Windows PowerShell:

    $env:USE_HF_EMBEDDINGS="true"
    streamlit run app.py

macOS / Linux:

    USE_HF_EMBEDDINGS=true streamlit run app.py

The first run downloads the model, so internet access is needed. The model
then runs locally on CPU. Keep TF-IDF as the fallback if memory usage is too
high or model installation is not practical.

8. ADD REAL COLLEGE DATA
------------------------
Edit data/colleges.csv. Keep these column names:

    college, city, state, course, level, eligibility, description

Use one row per course offered by a college. Prefer official sources and
record the date on which you verified information in your own data workflow.
Do not invent admission requirements or imply a match guarantees admission.

Suggested future columns:
- official_website
- admission_url
- annual_fee
- duration
- accreditation
- last_verified

Validate data before publishing it. Avoid collecting personal student data
unless it is genuinely required and handled securely.

9. TEST THE APPLICATION
-----------------------
Test at least these cases:
- A clear course query
- A query with a preferred location
- A query with no matching result
- Empty or unusual input
- A CSV with missing values
- A location filter that removes all matches

Check that the app says when it cannot find a match. Similarity scores are
not admission probabilities or college quality ratings.

10. PUSH THE PROJECT TO GITHUB
------------------------------
Create a new empty repository on GitHub. Do not add a README there if you
already have this local README.

In the VS Code terminal, from the project root:

    git init
    git add .
    git status
    git commit -m "Initial course and college finder chatbot"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/course-college-finder.git
    git push -u origin main

Replace YOUR-USERNAME with your GitHub username and use your actual
repository URL. GitHub may ask you to authenticate through a browser.

Before pushing:
- Confirm .venv is not staged.
- Never commit passwords, API tokens, private student data or .env files.
- Review the CSV for accuracy and licensing/permission to use the data.

11. SUGGESTED DEVELOPMENT COURSE
--------------------------------
Module 1: Environment setup
  Install Python, Git and VS Code; create and activate a virtual environment.

Module 2: Python foundations
  Practise variables, functions, lists, dictionaries, file handling and errors.

Module 3: Data preparation
  Learn CSV structure, pandas, missing values and data validation.

Module 4: NLP fundamentals
  Learn tokenization, TF-IDF, vectorization and cosine similarity.

Module 5: Hugging Face
  Understand model cards, embeddings, model downloads and CPU inference.
  Compare MiniLM results against the TF-IDF baseline.

Module 6: Chat interface
  Learn Streamlit, session state, chat input and result rendering.

Module 7: Testing and optimization
  Measure RAM/CPU, cache the model and data, reduce dataset size if needed,
  and avoid loading a model on every user message.

Module 8: Git and GitHub
  Learn commits, branches, remote repositories and pushing updates.

12. NEXT IMPROVEMENTS
---------------------
- Add a verified college dataset and official links.
- Add filters for fees, course duration and admission eligibility.
- Add a SQLite database when CSV becomes difficult to manage.
- Add a feedback button for incorrect or outdated results.
- Add a remote Hugging Face Inference API for generated explanations only
  if needed; keep secrets in environment variables and never commit tokens.
- Add automated tests and deployment after the local version is stable.

TROUBLESHOOTING
---------------
"streamlit is not recognized":
    Activate .venv and run: python -m streamlit run app.py

"ModuleNotFoundError":
    Activate .venv and run: pip install -r requirements.txt

Hugging Face model download fails:
    Check internet access, retry later, or return to default TF-IDF mode.

RAM usage is too high:
    Close other applications, stop the app, use TF-IDF mode, and avoid the
    optional MiniLM dependencies until the baseline is stable.

CSV file not found:
    Run Streamlit from the project root directory and check data/colleges.csv.

END
---
Build in small stages: get the TF-IDF app working first, test it, then add
Hugging Face embeddings and real verified college data.
