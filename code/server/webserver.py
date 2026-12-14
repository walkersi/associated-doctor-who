from flask import Flask, g
from flask import render_template, abort, request
from datetime import datetime as isodate
from datetime import timezone, timedelta

# set up the app
app = Flask(__name__)

# root landing page
@app.get('/')
def root():
    return render_template("index.html")

# endpoint:
# get tier list template data for given artist
@app.get("/artists/<id>")
def get_artist_data(id=None):
    if not id:
        # no id specified
        abort(400)
    else:
        try:
            # open a connection to the API/DB and store it into app context
            if "api" not in g: 
                g.api = API()
            artist_data = g.api.get_artist_data(id)
            # note that the artist is present in the cache
            presence_cache.add(id)

            # if caching check in header, only send if stale
            if request.if_modified_since:
                # check when artist record was updated
                last_updated = g.api.get_date_from_artist_data(artist_data)
                last_updated = isodate.fromisoformat(last_updated)

                if normalise_cache_datetime(request.if_modified_since) > last_updated:
                    # cache is not stale
                    abort(304)
            
            # cache is stale or caching unspecified, so send (autogenerate json from returned dict)
            return artist_data

        except IllegalCallException as exc:
            # reject request with relevant status code if API call refused
            print(exc)
            abort(exc.get_status())

# endpoint
# tell server to download relevant assets for tier list template creation
@app.post("/artists/<id>")
def post_artist_id(id: str=None):
    if not id:
        # no id specified
        abort(400)
    else:
        try:
            # open a connection to the API/DB and store it into app context
            if "api" not in g: 
                g.api = API()

            # check the template doesn't already exist in the db
            if not presence_cache.exists(id):
                # check get cache first to avoid slow db query
                g.api.check_template_already_exists(id)

            # create the template, returning relevant API HTTP code
            status = g.api.create_artist_template(id)
            return '', status

        except APIException as exc:
            # reject request with relevant status code if API call refused
            print(exc)
            abort(exc.get_status())


@app.teardown_appcontext
# handle db safety when request completes/errors
def clean_up_api(exception):
    api = g.pop("api", None)
    if api is not None:
        api.disconnect()

# given a datetime that *may* be unaware, normalises the datetime so that
# the returned datetime always has a timezone encoded.
# note that this cannot guess the request origin timezone, and should be used
#  for caching staleness detection only
def normalise_cache_datetime(if_modified_since: isodate):
    # if request time has no timezone encoded, add an arbitrary one        
    if not if_modified_since.tzname():
        # this prevents TypeError when comparing naive/aware datetimes
        if_modified_since = if_modified_since.replace(tzinfo=timezone.utc)
        # offset by one day to overcompensate (avoid staleness)
        if_modified_since -= timedelta(days=1)

    return if_modified_since