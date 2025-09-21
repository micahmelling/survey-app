from flask import Flask, request, render_template, session, redirect, url_for, flash
import uuid
import sqlite3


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
    if logged_in:
        return render_template("survey.html")
    return redirect(url_for('login'))


@app.route("/submit", methods=["POST", "GET"])
def submit():
    question = request.form.get("question")
    answer = request.form.get("answer")

    conn = sqlite3.connect("survey.db")
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO survey_responses (answer, question, session_uid, username)
    VALUES (?, ?, ?, ?)
    """, (answer, question, session['uid'], session['username']))
    conn.commit()
    conn.close()

    return render_template("answer.html", question=question, answer=answer)


if __name__ == "__main__":
    app.run()

    # TODO: build out specific questions for the project
    # demo: age, gender
    # health: height, weight (calculate bmi on the backend)
    # financial: net worth, current income

    # TODO: improve logging of answers to help with ML modeling (question_uid)
    # TODO: we want to render previous answers to questions for the user

    # TODO: hook up authentication to a database table if we want
    # TODO: mock machine learning service that takes answers and renders a prediction

    # TODO: add deployment files (Dockerfile, etc)
    # TODO: mock a zappa deployment
