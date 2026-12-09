from flask import Flask, render_template, request, redirect, url_for, flash, make_response
from advisor import assess_student, build_report
from storage import load_student, save_student
import csv
import io

app = Flask(__name__)
app.secret_key = "change-this-local-demo-key"

@app.route("/", methods=["GET", "POST"])
def index():
    student = load_student()
    if request.method == "POST":
        try:
            student.update({
                "name": request.form.get("name", "Student").strip() or "Student",
                "project": request.form.get("project", "Internship Project").strip() or "Internship Project",
                "total_tasks": max(1, int(request.form.get("total_tasks", 10))),
                "completed_tasks": max(0, int(request.form.get("completed_tasks", 0))),
                "days_left": max(0, int(request.form.get("days_left", 7))),
                "hours_per_day": max(0.0, float(request.form.get("hours_per_day", 2))),
                "overdue_tasks": max(0, int(request.form.get("overdue_tasks", 0))),
                "difficulty": request.form.get("difficulty", "Medium"),
                "challenge": request.form.get("challenge", "").strip()
            })
            student["completed_tasks"] = min(student["completed_tasks"], student["total_tasks"])
            student["overdue_tasks"] = min(student["overdue_tasks"], student["total_tasks"] - student["completed_tasks"])
            save_student(student)
            flash("Progress updated successfully.", "success")
        except ValueError:
            flash("Please enter valid numbers in the progress fields.", "error")
        return redirect(url_for("index"))

    result = assess_student(student)
    return render_template("index.html", student=student, result=result)

@app.route("/report.csv")
def report():
    student = load_student()
    result = assess_student(student)
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Field", "Value"])
    for key, value in build_report(student, result).items():
        writer.writerow([key.replace("_", " ").title(), value])
    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = "attachment; filename=completion_advisor_report.csv"
    response.headers["Content-Type"] = "text/csv; charset=utf-8"
    return response

if __name__ == "__main__":
    app.run(debug=True)
