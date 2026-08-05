# 🛡️ CyberComply

**CyberComply** is a Flask-based cybersecurity compliance assessment platform that enables organizations to evaluate their security posture against leading compliance frameworks including **ISO 27001**, **NIST Cybersecurity Framework (CSF)**, and **CIS Controls**.

The platform generates compliance scores, identifies missing security controls, provides remediation recommendations, stores assessment history in a SQLite database, and exports professional PDF compliance reports.

---

## Features

- ✅ Assess organizations against:
  - ISO 27001
  - NIST Cybersecurity Framework (CSF)
  - CIS Controls

- ✅ Calculate overall compliance score

- ✅ Automatic risk level classification
  - Low
  - Medium
  - High

- ✅ Identify implemented and missing security controls

- ✅ Generate security recommendations for missing controls

- ✅ Export compliance reports as PDF

- ✅ Store assessment history using SQLite

- ✅ Dashboard showing:
  - Total assessments
  - Average compliance score
  - Number of high-risk assessments

- ✅ Responsive Bootstrap user interface

---

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- Bootstrap 5
- Jinja2
- SQLite
- ReportLab

---

## Project Structure

```
CyberComply/
│
├── app.py
├── controls.py
├── database.py
├── pdf_generator.py
├── recommendations.py
├── requirements.txt
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── assessment.html
│   ├── report.html
│   ├── dashboard.html
│   └── history.html
│
├── static/
│   └── style.css
│
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/CyberComply.git
```

Navigate to the project

```bash
cd CyberComply
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser and visit

```
http://127.0.0.1:5000
```

---

## Screenshots

### Home Page

*(Add screenshot here)*

---

### Assessment Page

*(Add screenshot here)*

---

### Compliance Report

*(Add screenshot here)*

---

### Dashboard

*(Add screenshot here)*

---

### Assessment History

*(Add screenshot here)*

---

### PDF Report

*(Add screenshot here)*

---

## Future Improvements

- User authentication and role-based access control
- Organization management
- Additional compliance frameworks
- Interactive analytics and charts
- REST API integration
- Cloud deployment
- Multi-user support
- Email report delivery

---

## Author

**Inayah Imran**

Final-year Computer Science (Cybersecurity) Student
University of Wollongong in Dubai

GitHub: https://github.com/inayahuni22
