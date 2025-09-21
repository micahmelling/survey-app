import sqlite3
import pandas as pd


pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)


# conn = sqlite3.connect("survey.db")
# cursor = conn.cursor()

# out = cursor.execute(
#     """select * from survey_responses"""
# )
# print(out.fetchall())

# df = pd.read_sql("""select * from survey_responses""", conn)
# print(df)


def pull_most_recent_answer(username, question_uid):
    conn = sqlite3.connect("survey.db")
    query = f"""
    select answer, created_at
    from survey_responses
    where username = '{username}'
    and question_uid = '{question_uid}'
    ;"""
    df = pd.read_sql(query, conn)
    df = df.sort_values(by=['created_at'], ascending=True)
    df = df.tail(1)
    conn.close()
    return df


df = pull_most_recent_answer(username='micahmelling', question_uid='q3-age')


# conn.commit()
# conn.close()


