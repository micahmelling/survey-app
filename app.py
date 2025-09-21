import pandas as pd
from flask import Flask, request, render_template, session, redirect, url_for, flash
import uuid
import sqlite3

from utils import pull_most_recent_answers_by_user, FakeModel


app = Flask(__name__)
# TODO: do not hard code; rather pull from a secrets value
app.secret_key = "hermoine_granger"
APP_TOKEN = "let_me_in"



@app.before_request
def set_session_uid():
    """
    Sets a UID for each session
    """
    uid = str(uuid.uuid4())
    session["uid"] = uid


@app.route("/health", methods=["POST", "GET"])
def health():
    """
    Health check endpoint that wil confirm if the app is healthy
    """
    return "app is healthy"


@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == 'POST':
        form_submission = request.form
        username = str(form_submission['username'])
        token = str(form_submission['token'])
        if token == APP_TOKEN:
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('home'))
        else:
            flash('Credentials are not valid. Please try again.')
    return render_template('login.html')


@app.route("/", methods=["POST", "GET"])
def home():
    """
    Home route that will confirm if the app is healthy
    """
    logged_in = session.get('logged_in', False)
    username = session.get('username', '')
    user_answers = pull_most_recent_answers_by_user(username=username)

    q1_height = user_answers.loc[user_answers['question_uid'] == 'q1-height']['answer'].iloc[0]
    q2_weight = user_answers.loc[user_answers['question_uid'] == 'q2-weight']['answer'].iloc[0]
    q3_age = user_answers.loc[user_answers['question_uid'] == 'q3-age']['answer'].iloc[0]
    q4_worth = user_answers.loc[user_answers['question_uid'] == 'q4-worth']['answer'].iloc[0]

    if logged_in:
        return render_template(
            "survey.html",
            q1_height=q1_height,
            q2_weight=q2_weight,
            q3_age=q3_age,
            q4_worth=q4_worth
        )
    return redirect(url_for('login'))


@app.route("/submit", methods=["POST", "GET"])
def submit():
    question = request.form.get("question")
    answer = request.form.get("answer")
    question_uid = request.form.get("uid")

    conn = sqlite3.connect("survey.db")
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO survey_responses (answer, question, session_uid, username, question_uid)
    VALUES (?, ?, ?, ?, ?)
    """, (answer, question, session['uid'], session['username'], question_uid))
    conn.commit()
    conn.close()

    return render_template("answer.html", question=question, answer=answer)


@app.route("/predict", methods=["POST"])
def predict():
    """
    Endpoint to make predictions
    """
    username = session.get('username', '')
    user_answers = pull_most_recent_answers_by_user(username=username)
    prediction = FakeModel().predict_proba(df=user_answers)[1]
    return {
        'prediction': prediction
    }


# TODO: use gunicorn in production
if __name__ == "__main__":
    app.run(debug=True)

    # TODO: could do zappa deployment as a further cloud mock
    # need certified endpoint with SSL cert because we have a redirect
    # https://github.com/micahmelling/prod-app-workshop
