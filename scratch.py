import sqlite3


conn = sqlite3.connect("survey.db")
cursor = conn.cursor()

out = cursor.execute(
    """select * from survey_responses"""
)
print(out.fetchall())

conn.commit()
conn.close()


