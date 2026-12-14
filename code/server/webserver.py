from flask import Flask, g
from flask import render_template, abort, request

from server.data_manager import DataManager
from server.validation import *

# set up the app
app = Flask(__name__)
# load the preprocessed story data just once
data_manager = DataManager()

# root landing page
@app.get('/')
def root():
    return render_template("index.html")

# endpoint:
# get 
@app.get("/api/v1/guess")
def guess_story():
    shows = request.args.get("shows")
    target = request.args.get("target")
    guess = request.args.get("guess")
    # run basic validation
    if not shows or not guess or not target:
        # unspecified or empty - bad request
        abort(400)
        return

    # run application validation
    try:
        assert validate_shows(shows)
        assert validate_story_slug(shows, target, data_manager.get_processed_state())
        assert validate_story_slug(shows, guess, data_manager.get_processed_state())
    except AssertionError:
        # invalid argument(s)
        abort(404)
        return

    # run similarity calculation
        


@app.teardown_appcontext
# handle db safety when request completes/errors
def clean_up_api(exception):
    #api = g.pop("api", None)
    #if api is not None:
    #    api.disconnect()
    pass