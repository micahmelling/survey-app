import sqlite3


conn = sqlite3.connect("../survey.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS survey_responses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TIMESTAMP DEFAULT (datetime('now')),
    answer VARCHAR(255),
    question VARCHAR(255),
    session_uid VARCHAR(255),
    username VARCHAR(255),
    question_uid VARCHAR(255) NOT NULL DEFAULT 'unknown'
)
""")


conn.commit()
conn.close()

# out = cursor.execute(
#     """select * from survey_responses"""
# )
# print(out.fetchall())
