# AI Internship Completion Advisor

**Task ID:** AI-SS-011  
**Domain:** Student Support & Internship Management

A student-support web application that tracks internship/project progress, estimates completion risk, and suggests practical next steps.

## Features
- Progress assessment from total and completed tasks.
- Predictive risk estimate using a Scikit-learn Random Forest classifier.
- NLP-style challenge keyword extraction (NLTK stopwords when available; safe fallback otherwise).
- Personalized completion recommendations.
- Predicted completion estimate and suggested workflow.
- CSV progress report download.
- JSON file storage; no database required.
- Responsive Flask web dashboard.

## Technology stack
- Python
- Flask
- NLTK (optional stopword corpus; fallback included)
- Scikit-learn and NumPy
- Pandas listed for future report/data analysis extensions
- HTML and CSS

## Run locally (Windows)
1. Install Python 3.10 or newer.
2. Extract this project folder.
3. Open Command Prompt inside the project folder.
4. Create and activate a virtual environment:

   ```bash
   py -m venv .venv
   .venv\\Scripts\\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the application:

   ```bash
   python app.py
   ```

7. Open `http://127.0.0.1:5000` in your browser.
8. Update the student/task values and click **Update progress & get advice**.
9. Click **Download progress report (CSV)** to export the report.

## How it works
1. The student enters project name, task count, completed tasks, days remaining, daily available hours, overdue tasks and a short description of their challenge.
2. The application calculates completion percentage.
3. A Random Forest model trained on reproducible synthetic demonstration records estimates a low/medium/high risk category. This is a learning prototype, not a validated real-world prediction model.
4. A lightweight NLP function extracts meaningful keywords from the student's challenge and combines them with progress rules to produce suggestions.
5. The report route exports the current assessment as CSV.

## Project structure
```text
completion_advisor_project/
├── app.py
├── advisor.py
├── storage.py
├── student_data.json
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Limitations and future improvements
- The prediction model currently uses synthetic sample data. For a research-grade model, replace it with a properly collected, consented, representative dataset and evaluate it using held-out test data.
- The current NLP component uses keyword extraction. It can be extended with spaCy/BERT intent classification.
- Add login, mentor access and email reminders only when a secure backend is available.

## Demo checklist
- Show the dashboard.
- Change completed tasks and days remaining.
- Show the updated progress and risk estimate.
- Enter a challenge such as "I am delayed with testing and documentation".
- Show the personalized action plan.
- Download and open the CSV report.

## Submission checklist
- Push the complete project folder to a **public GitHub repository**.
- Keep this README in the repository and add the internship task URL.
- Record a short screen demonstration and upload it to YouTube (or the platform specified by the internship portal).
- Add the repository and video links to the portal submission fields.
