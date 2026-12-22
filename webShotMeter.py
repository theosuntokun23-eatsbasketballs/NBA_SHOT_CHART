from flask import Flask, render_template, request
from nba_api.stats.static import players
# imports flask, render template which is basically html code, and request lets you submit forms which will be important later
from shotMeterFunc import get_shot_rating
# imports the algorithm that gets shot rating into this file
app = Flask(__name__)
# creates web application

actions = [
    "Jump Shot",
    "Step Back Jump shot",
    "Driving Reverse Layup Shot",
    "Running Jump Shot",
    "Cutting Layup Shot",
    "Driving Floating Bank Jump Shot",
    "Pullup Jump shot",
    "Driving Layup Shot",
    "Driving Finger Roll Layup Shot",
    "Driving Floating Jump Shot",
    "Running Layup Shot",
    "Cutting Finger Roll Layup Shot",
    "Driving Hook Shot",
    "Turnaround Jump Shot",
    "Finger Roll Layup Shot",
    "Running Finger Roll Layup Shot",
    "Floating Jump shot",
    "Turnaround Fadeaway shot",
    "Running Pull-Up Jump Shot",
    "Driving Dunk Shot",
    "Turnaround Fadeaway Bank Jump Shot",
    "Hook Shot",
    "Layup Shot",
    "Fadeaway Bank shot",
    "Fadeaway Jump Shot",
    "Reverse Layup Shot",
    "Alley Oop Layup shot",
    "Tip Layup Shot",
    "Jump Bank Shot",
    "Putback Layup Shot",
    "Running Reverse Layup Shot"
]
# This the list of possible actions in nba api, flask has this list so my html code can loop through it and create a dropdown menu

@app.route("/")
# Run this function when the website is visited
def home():

    all_players = players.get_players()
# gets a list of all nba players and stores it (change this later)
    return render_template(
        "index.html",
        players=players.get_active_players(),
        actions=actions
    )
# loads html and passes the players and player actions into it which can be seen in both dropdown menus

@app.route("/calculate", methods=["POST"])
# Run the below method when data is sent (green button is clicked)
def calculate():

    name = request.form["player"]
    action = request.form["action"]
    location = request.form["location"]
    poss = request.form["possession"]

    drb = int(request.form["dribbles"])
    dist = int(request.form["defender_distance"])
    time = int(request.form["shot_clock"])

    shot_rating, description = get_shot_rating(
        name,
        action,
        location,
        poss,
        drb,
        dist,
        time
    )
# takes in all the data from the website and puts it into the algorithm; request and form pertain to browser data
    return render_template(
        "index.html",
        players=players.get_players(),
        actions=actions,
        shot_rating=shot_rating,
        description=description
    )
# gives the results

if __name__ == "__main__":
    app.run(debug=True)