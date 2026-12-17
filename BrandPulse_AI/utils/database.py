
import sqlite3
import os

DB_NAME = "data/brandpulse.db"


def connect_db():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_NAME)


# Create database tables
def create_table():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            platform TEXT,
            topic TEXT,
            likes INTEGER,
            comments INTEGER,
            shares INTEGER,
            reach INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            recommendation TEXT,
            platform TEXT,
            topic TEXT,
            expected REAL,
            actual REAL,
            likes INTEGER,
            comments INTEGER,
            shares INTEGER,
            reach INTEGER,
            result TEXT
        )
    """)

    conn.commit()
    conn.close()


# Save a post
def add_post(post):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO posts
        (platform, topic, likes, comments, shares, reach)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        post["Platform"],
        post["Topic"],
        post["Likes"],
        post["Comments"],
        post["Shares"],
        post["Reach"]
    ))

    conn.commit()
    conn.close()


# Retrieve posts
def get_posts():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT platform, topic, likes, comments, shares, reach
        FROM posts
        ORDER BY id
    """)

    rows = cursor.fetchall()
    conn.close()

    columns = [
        "Platform",
        "Topic",
        "Likes",
        "Comments",
        "Shares",
        "Reach"
    ]

    return [
        dict(zip(columns, row))
        for row in rows
    ]


# Save feedback experiment
def add_feedback(feedback):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO feedback
        (recommendation, platform, topic, expected, actual,
         likes, comments, shares, reach, result)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        feedback["recommendation"],
        feedback["platform"],
        feedback["topic"],
        feedback["expected"],
        feedback["actual"],
        feedback["likes"],
        feedback["comments"],
        feedback["shares"],
        feedback["reach"],
        feedback["result"]
    ))

    conn.commit()
    conn.close()


# Retrieve feedback experiments
def get_feedback():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT recommendation, platform, topic, expected,
               actual, likes, comments, shares, reach, result
        FROM feedback
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    columns = [
        "Recommendation",
        "Platform",
        "Topic",
        "Expected Engagement",
        "Actual Engagement",
        "Likes",
        "Comments",
        "Shares",
        "Reach",
        "Result"
    ]

    return [
        dict(zip(columns, row))
        for row in rows
    ]
