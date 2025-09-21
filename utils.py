import sqlite3
import pandas as pd
import numpy as np


class FakeModel:
    def __int__(self):
        pass

    @staticmethod
    def predict_proba(df):
        return np.array([0.1, 0.9])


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


def pull_most_recent_answers_by_user(username):
    conn = sqlite3.connect("survey.db")
    query = f"""
    select answer, question_uid, created_at, username
    from survey_responses
    where username = '{username}'
    ;"""
    df = pd.read_sql(query, conn)
    df = df.sort_values(by=['created_at'], ascending=True)
    df = df.drop_duplicates(subset=['username', 'question_uid'], keep='last')
    conn.close()
    return df

