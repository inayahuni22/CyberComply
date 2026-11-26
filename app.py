from flask import Flask, render_template, request, send_file
from controls import frameworks
from recommendations import recommendations
from datetime import datetime
from pdf_generator import generate_pdf
from database import (
    create_database,
    save_assessment,
    get_assessments,
    get_dashboard_data
)

app = Flask(__name__)

# Create database when the app starts
create_database()


@app.route("/")
def home():
    total, average, high = get_dashboard_data()

    return render_template(
        "index.html",
        frameworks=frameworks.keys(),
        assessments=get_assessments(),
        total=total,
        average=average,
        high=high,
        today=datetime.now().strftime("%Y-%m-%d")
    )


@app.route("/assessment", methods=["POST"])
def assessment():

    selected_framework = request.form["framework"]
    organization = request.form["organization"]
    assessor = request.form["assessor"]
    department = request.form["department"]

    controls = frameworks[selected_framework]

    return render_template(
        "assessment.html",
        framework=selected_framework,
        controls=controls,
        organization=organization,
        assessor=assessor,
        department=department,
        today=datetime.now().strftime("%Y-%m-%d")
    )


@app.route("/report", methods=["POST"])
def report():

    framework = request.form["framework"]
    organization = request.form["organization"]
    assessor = request.form["assessor"]
    department = request.form["department"]

    completed = request.form.getlist("completed_controls")

    total_controls = len(frameworks[framework])
    completed_count = len(completed)

    score = round((completed_count / total_controls) * 100)

    if score >= 90:
        risk = "Low"
    elif score >= 70:
        risk = "Medium"
    else:
        risk = "High"

    # Missing Controls
    missing = []

    for control in frameworks[framework]:
        if control not in completed:
            missing.append(control)

    # Recommendations
    recommendation_list = []

    for control in missing:
        if control in recommendations:
            recommendation_list.append(recommendations[control])

    # Assessment Date
    assessment_date = datetime.now().strftime("%d %B %Y")
   
    # Save assessment into SQLite
    save_assessment(
        organization,
        assessor,
        department,
        framework,
        score,
        risk,
        assessment_date
    )

    return render_template(
        "report.html",
        framework=framework,
        organization=organization,
        assessor=assessor,
        department=department,
        assessment_date=assessment_date,
        score=score,
        risk=risk,
        completed=completed,
        missing=missing,
        total=total_controls,
        recommendations=recommendation_list,
        controls=frameworks[framework],
        recommendation_map=recommendations,
        today=datetime.now().strftime("%Y-%m-%d")
    )


@app.route("/download_pdf", methods=["POST"])
def download_pdf():

    generate_pdf(
        "compliance_report.pdf",
        request.form["organization"],
        request.form["assessor"],
        request.form["department"],
        request.form["date"],
        request.form["framework"],
        request.form["score"],
        request.form["risk"],
        request.form.getlist("completed"),
        request.form.getlist("missing"),
        request.form.getlist("recommendations")
    )

    return send_file(
        "compliance_report.pdf",
        as_attachment=True
    )

@app.route("/history")
def history():

    assessments = get_assessments()

    return render_template(
        "history.html",
        assessments=assessments,
        today=datetime.now().strftime("%Y-%m-%d")
    )

@app.route("/dashboard")
def dashboard():

    total, average, high = get_dashboard_data()

    return render_template(
        "dashboard.html",
        total=total,
        average=average,
        high=high,
        today=datetime.now().strftime("%Y-%m-%d")
    )

if __name__ == "__main__":
    app.run(debug=True)