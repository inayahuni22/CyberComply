# CyberComply

A web-based cybersecurity compliance assessment tool. An assessor records which controls an organisation has in place against ISO 27001, NIST CSF or CIS Controls, and CyberComply produces a compliance score, a risk rating, the gaps with recommendations, and a downloadable PDF report.

![Compliance report](docs/report.png)

## Features

- **Three frameworks:** ISO 27001, NIST Cybersecurity Framework (CSF) and CIS Controls, each with its own control set and IDs (for example `NIST-05`).
- **Scoring and risk rating:** the score is the share of controls in place. 90% or more is Low risk, 70% or more is Medium, and anything lower is High.
- **Gap analysis:** every missing control is listed with a specific recommendation.
- **Report view:** the score, the risk rating, and a segmented bar showing each control as in place or a gap.
- **PDF export:** a styled report matching the web view, generated with ReportLab.
- **History and dashboard:** every assessment is stored in SQLite, with total assessments, average score and high-risk count shown on the home page and dashboard.

## Screenshots

### New assessment and recent results
![Home page](docs/home.png)

### Control checklist
![Assessment](docs/assessment.png)

### PDF report
![PDF report](docs/pdf.png)

## How it works

1. The assessor enters the organisation, assessor name, department and framework.
2. They tick each control that is in place.
3. The app calculates the score, assigns a risk level, looks up recommendations for the gaps, and saves the result.
4. The report can be downloaded as a PDF.

## Tech stack

- Python and Flask
- SQLite for assessment history
- Jinja2 templates with a hand-written stylesheet (no CSS framework)
- ReportLab for PDF generation

## Run it

```bash
git clone https://github.com/inayahuni22/cybercomply.git
cd cybercomply
python -m venv venv
```

Activate the virtual environment.

Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source venv/bin/activate
```

Install the dependencies and start the app:

```bash
python -m pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:5000`.

## Project structure

```text
cybercomply/
├── app.py               Flask routes and scoring
├── controls.py          control lists for each framework
├── recommendations.py   recommendation for each control
├── database.py          SQLite storage and dashboard figures
├── pdf_generator.py     PDF report
├── templates/           page templates
├── static/              stylesheet
├── docs/                screenshots
└── requirements.txt
```

## Limitations

- Every control carries equal weight, so the score is a simple percentage. Real assessments weight controls by importance and evidence.
- The control lists are a simplified subset of each framework, not the full official control catalogues.
- There are no user accounts, and all assessments share one local database.

## Possible next steps

- Weight controls by risk and map each one to its official reference (for example ISO 27001 Annex A).
- Allow partial compliance and evidence notes per control.
- Add user accounts and per-organisation history.
- Show score trends over time for repeat assessments.

## AI disclosure

The original application was written by me. The UI and PDF redesign was carried out with Claude Code, working from design direction and step-by-step review by me.

## Author

**Inayah Imran**, final-year Computer Science (Cybersecurity) student, University of Wollongong in Dubai
