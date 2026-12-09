"""NLP guidance, progress assessment and a small predictive analytics model."""
import re
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import numpy as np

def _train_demo_model():
    # Synthetic examples make the project runnable without downloading a dataset.
    rng = np.random.default_rng(42)
    n = 600
    completion = rng.uniform(0, 100, n)
    days_left = rng.integers(0, 31, n)
    overdue = rng.integers(0, 8, n)
    hours = rng.uniform(0.5, 8, n)
    remaining = 100 - completion
    risk_score = (remaining > days_left * hours * 5).astype(int) + (overdue >= 3).astype(int) + (days_left <= 3).astype(int)
    labels = (risk_score >= 2).astype(int)
    X = np.column_stack([completion, days_left, overdue, hours])
    model = make_pipeline(StandardScaler(), RandomForestClassifier(n_estimators=120, random_state=42, class_weight="balanced"))
    model.fit(X, labels)
    return model

MODEL = _train_demo_model()

def extract_keywords(text):
    """Simple NLP keyword extraction; uses NLTK stopwords if available."""
    words = re.findall(r"[a-zA-Z]{3,}", (text or "").lower())
    try:
        from nltk.corpus import stopwords
        stops = set(stopwords.words("english"))
    except Exception:
        stops = {"the", "and", "for", "with", "this", "that", "have", "need", "not", "but", "are", "was", "you"}
    return [w for w in words if w not in stops][:12]

def make_recommendations(student, progress, risk_label):
    challenge = student.get("challenge", "")
    keywords = extract_keywords(challenge)
    tips = []
    if progress < 30:
        tips.append("Start with one small, clearly defined task and finish it before moving to the next.")
    elif progress < 70:
        tips.append("Group similar tasks and work on the highest-priority unfinished item first.")
    else:
        tips.append("Focus on testing, documentation and final review rather than adding new features.")
    if student["days_left"] <= 3:
        tips.append("Create a short daily checklist and reserve the final work session for testing and submission.")
    else:
        tips.append(f"Schedule about {max(1, round((student['total_tasks']-student['completed_tasks']) / max(1, student['days_left'])))} task(s) per day.")
    if student["overdue_tasks"] > 0:
        tips.append("Review overdue tasks, split each into smaller steps, and update the due dates realistically.")
    if keywords:
        tips.append("Your challenge mentions: " + ", ".join(keywords[:5]) + ". Add a specific action for this issue to today's plan.")
    if risk_label == "High":
        tips.append("Ask your mentor for clarification or support early if a blocker cannot be resolved in one work session.")
    return tips

def assess_student(student):
    total = max(1, int(student.get("total_tasks", 1)))
    completed = min(total, max(0, int(student.get("completed_tasks", 0))))
    progress = round(completed / total * 100, 1)
    features = np.array([[progress, int(student.get("days_left", 0)),
                          int(student.get("overdue_tasks", 0)),
                          float(student.get("hours_per_day", 1))]])
    risk_probability = float(MODEL.predict_proba(features)[0][1])
    # Interpretable rule overlay keeps advice understandable for students.
    if risk_probability >= 0.65:
        risk = "High"
    elif risk_probability >= 0.35:
        risk = "Medium"
    else:
        risk = "Low"
    predicted = max(0, min(100, round(progress + (float(student.get("hours_per_day", 1)) * max(0, int(student.get("days_left", 0))) * 4))))
    if progress >= 100:
        predicted = 100
        risk = "Low"
    recommendations = make_recommendations(student, progress, risk)
    return {
        "progress": progress,
        "remaining": total - completed,
        "risk": risk,
        "risk_probability": round(risk_probability * 100),
        "predicted_completion": predicted,
        "recommendations": recommendations,
        "status": "Completed" if progress >= 100 else ("On track" if risk == "Low" else "Needs attention")
    }

def build_report(student, result):
    return {
        "student_name": student.get("name", "Student"),
        "project_name": student.get("project", "Internship Project"),
        "total_tasks": student["total_tasks"],
        "completed_tasks": student["completed_tasks"],
        "remaining_tasks": result["remaining"],
        "progress_percent": result["progress"],
        "days_left": student["days_left"],
        "risk_level": result["risk"],
        "risk_probability_percent": result["risk_probability"],
        "predicted_completion_percent": result["predicted_completion"],
        "recommendations": " | ".join(result["recommendations"])
    }
