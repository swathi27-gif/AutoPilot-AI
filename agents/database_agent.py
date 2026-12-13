
import sqlite3
import json


def initialize_db():

    connection = sqlite3.connect("autopilot.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            title TEXT,
            problem TEXT,
            category TEXT,
            answers TEXT,
            investigation TEXT,
            approval_status TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_request(name, title, problem, category, answers):

    connection = sqlite3.connect("autopilot.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO requests
        (name, title, problem, category, answers, approval_status)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        name,
        title,
        problem,
        category,
        json.dumps(answers),
        "Pending"
    ))

    request_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return request_id


def update_request_answers(request_id, answers):

    connection = sqlite3.connect("autopilot.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE requests
        SET answers = ?
        WHERE id = ?
    """, (
        json.dumps(answers),
        request_id
    ))

    connection.commit()
    connection.close()


def update_investigation(request_id, investigation):

    connection = sqlite3.connect("autopilot.db")
    cursor = connection.cursor()

    investigation_json = json.dumps(
        investigation,
        default=int
    )

    cursor.execute("""
        UPDATE requests
        SET investigation = ?
        WHERE id = ?
    """, (
        investigation_json,
        request_id
    ))

    connection.commit()
    connection.close()


def update_approval_status(request_id, status):

    connection = sqlite3.connect("autopilot.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE requests
        SET approval_status = ?
        WHERE id = ?
    """, (
        status,
        request_id
    ))

    connection.commit()
    connection.close()


def get_all_requests():

    connection = sqlite3.connect("autopilot.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM requests
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records
