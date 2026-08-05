# 🛡️ CyberComply

CyberComply is a web-based cybersecurity compliance assessment platform that helps organizations evaluate their security posture against leading cybersecurity frameworks.

Users can perform compliance assessments, calculate compliance scores, determine organizational risk levels, generate recommendations, download professional PDF reports, and maintain a history of previous assessments.

---

## ✨ Features

- Assess organizations against:
  - ISO 27001
  - NIST Cybersecurity Framework (CSF)
  - CIS Controls

- Calculate overall compliance score

- Automatic risk classification
  - Low
  - Medium
  - High

- Generate tailored recommendations for missing security controls

- Download professional PDF compliance reports

- Store assessment history using SQLite

- Dashboard showing:
  - Total assessments
  - Average compliance score
  - High-risk assessments

- Responsive Bootstrap user interface

---

## 🛠️ Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Bootstrap 5
- ReportLab
- Jinja2

---

## 📸 Screenshots

### Home Page

![Home Page](home.png.png)

---

### Compliance Assessment

![Assessment](assessment.png.png)

---

### Compliance Report

![Report](report.png.png)

---

### Dashboard

![Dashboard](dashboard.png.png)

---

### Assessment History

![History](history.png.png)

---

## 📂 Project Structure

```text
CyberComply/
│
├── app.py
├── database.py
├── controls.py
├── recommendations.py
├── pdf_generator.py
├── requirements.txt
├── README.md
│
├── templates/
│
├── static/
│
└── screenshots/
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/inayahuni22/CyberComply.git
```

Move into the project

```bash
cd CyberComply
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

## Future Improvements

- User authentication
- Multi-user support
- More cybersecurity frameworks
- Charts and analytics
- Export to Excel
- Cloud database deployment
- REST API integration

---

## Author

**Inayah Imran**

Final-year Computer Science (Cybersecurity) Student

University of Wollongong in Dubai
