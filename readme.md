# Onboarding Application MVP
This application will spin up a survey, submit the results to a backend, and allow the user to fetch the
results of a ML model based on what they have inputted. This is a working mock, but it is a springboard for a full 
application. 

## Functionality
- run utilities/db_initialize.py to create sqlite database
- run app.py to run test server
- navigate to root endpoint on port 5000 and play with the functionality 
    -  login is required by default and then cookie is set to keep user logged in; a simple token is needed for initial access (see app code)
    -  data is tracked by username
    -  enter answers and submit results; see interactive responses
    -  hit a faux ML service that looks up data by user to make predictions
    -  see previously answered questions to show statefulness

## Design Choices and Future Improvements
Design Choices: 
- Focused on a solid backend that supported multiple features that can be scaled
- Opted for simple and clean UI that can be made more sophisticated over time
- Put an emphasis on transactional data capturing to enable ML work downstream
- Kept code simple and took approach where developer understood the technology stack
- Ensured all bases were covered and ensured dev decisions are reversible
- Saves survey progress along the way

Future Improvements
- Use a RDS DB in AWS like Postgres
- Put app secret values in a database
- Hook up user auth to Postgres - add logout functionality and reset password functionality
- Potentially render survey questions one at a time with a progress bar
- Make backend more responsive to every user interaction to aid them along the way
- Build out real ML service using even a prototype model and not a mock; explain what model does
- Add logging on the backend for troubleshooting
- Add a "help" section to explain the process to the user

## Running the Application Locally
```bash
$ python3.13 -m uv venv .
$ source .venv/bin/activate
$ uv pip install -r requirements.txt
```

## Notes on Possible Deployment
You can turn this app into a containerized app via Docker using the Dockerfile. It will boot gunicorn running over port 8000. 
The gunicorn calls also reference key and cert files that can be used for end-to-end encryption. These can be created
with OpenSSL. 

```bash
$ docker build -t survey .
$ docker run --rm -it diabetes
```
