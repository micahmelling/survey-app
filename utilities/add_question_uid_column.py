import sqlite3


conn = sqlite3.connect("../survey.db")
cursor = conn.cursor()


cursor.execute("""
ALTER TABLE survey_responses 
ADD COLUMN question_uid VARCHAR(255) NOT NULL DEFAULT 'unknown'
""")

conn.commit()
conn.close()