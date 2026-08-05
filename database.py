import sqlite3


def create_database():

    connection = sqlite3.connect("compliance.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assessments (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        organization TEXT,

        assessor TEXT,

        department TEXT,

        framework TEXT,

        score INTEGER,

        risk TEXT,

        assessment_date TEXT
    )
    """)

    connection.commit()
    connection.close()


def save_assessment(
    organization,
    assessor,
    department,
    framework,
    score,
    risk,
    assessment_date
):

    connection = sqlite3.connect("compliance.db")
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO assessments
    (
        organization,
        assessor,
        department,
        framework,
        score,
        risk,
        assessment_date
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        organization,
        assessor,
        department,
        framework,
        score,
        risk,
        assessment_date
    ))

    # Save changes
    connection.commit()

    # Close database
    connection.close()


def get_assessments():

    connection = sqlite3.connect("compliance.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            organization,
            assessor,
            department,
            framework,
            score,
            risk,
            assessment_date
        FROM assessments
        ORDER BY id DESC
    """)

    assessments = cursor.fetchall()

    connection.close()

    return assessments


def get_dashboard_data():

    connection = sqlite3.connect("compliance.db")
    cursor = connection.cursor()

    # Total assessments
    cursor.execute("SELECT COUNT(*) FROM assessments")
    total = cursor.fetchone()[0]

    # Average compliance score
    cursor.execute("SELECT AVG(score) FROM assessments")
    average = cursor.fetchone()[0]

    if average is None:
        average = 0

    average = round(average)

    # Number of High Risk assessments
    cursor.execute("""
        SELECT COUNT(*)
        FROM assessments
        WHERE risk = 'High'
    """)

    high = cursor.fetchone()[0]

    connection.close()

    return total, average, high