import sqlite3
import pandas as pd


pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)


conn = sqlite3.connect("survey.db")
cursor = conn.cursor()

# out = cursor.execute(
#     """select * from survey_responses"""
# )
# print(out.fetchall())

df = pd.read_sql("""select * from survey_responses""", conn)
print(df)

conn.commit()
conn.close()


