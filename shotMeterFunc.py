import pandas as pd
import nba_api

from nba_api.stats.static import players
# imports different nba players from nba api python library
from nba_api.stats.endpoints import (
    shotchartdetail,
    synergyplaytypes,
    playerdashptshots,
)
# nba api has different routes called endpoints and we're importing these three

def user_input():
    name = str(input("Name a Current Nba Player:"))
    action = str(input("Type the shot type:"))
    location = str(input("Name the court location:"))
    poss = str(input("Name the type of possession:"))
    drb = int(input("Enter an amount of dribbles:"))
    dist = int(input("Enter the distance of the closest defender(feet): "))
    time = int(input("How many seconds are on the shot clock: "))
    return name, action, location, poss, drb, dist, time
# This one actually isn't really important to the website, but it does intialize important variables for the calculation
def get_player_data(name,poss):
    player = players.find_players_by_full_name(name)
    # Using the name inputted to find the player in nba api
    shot = shotchartdetail.ShotChartDetail(
        team_id=0,
        player_id=player[0]["id"],
        season_nullable="2025-26",
        season_type_all_star="Regular Season",
        context_measure_simple="FGA"
        # initalizing the parameters for shot chart endpoint
    )

    plays = synergyplaytypes.SynergyPlayTypes(
        player_or_team_abbreviation="P",
        season="2025-26",
        season_type_all_star="Regular Season",
        per_mode_simple="PerGame",
        play_type_nullable=poss,
        type_grouping_nullable="Offensive"
        # initializing paremeters or synergy play type endpoint
    )
    details = playerdashptshots.PlayerDashPtShots(
        team_id=0,
        player_id=player[0]["id"],
        # finds the ID of the player inputted
        season="2025-26",
        season_type_all_star="Regular Season"
        # initializing parameters for player dash shots endpoint, player
    )
    df = shot.get_data_frames()[0]
    df2 = plays.get_data_frames()[0]
    # these convert the endpoints and their parameters into a single, easier to use dataframe
    df3 = details.get_data_frames()
    # in the first two the important data is in the first table, however for this one there is important data in many different tables, so I didn't specify a certain one cause I needed to use several
    return df, df2, df3
def get_action_percentage(df, action):
    act = df[df["ACTION_TYPE"] == action]
    return act["SHOT_MADE_FLAG"].mean()*100
# searches for the specific type of shot in the df and returns a percentage of how accurate the player was in this action
def get_location_percentage(df, location):
    loc = df[df["SHOT_ZONE_BASIC"] == location]
    return loc["SHOT_MADE_FLAG"].mean() *100
# searches for the place on the floor input and returns a percentage of how accurate the player was in this area
def get_possession_percentage(df2, name):
    spec_playa = df2[df2["PLAYER_NAME"] == name]
    return spec_playa["EFG_PCT"].iloc[0] *100
# iloc is used because a specific efg percentage is in this frame, whereas the other ones use a mean from all the shots
# searches for type of possession input and returns a percentage of how accurate player was
def get_dribble_amt_percentage(df3, drb):
    if drb == 0:
        dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "0 Dribbles"]
    elif drb == 1:
        dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "1 Dribble"]
    elif drb == 2:
        dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "2 Dribbles"]
    elif 3 <= drb <= 6:
        dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "3-6 Dribbles"]
    else:
        dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "7+ Dribbles"]
    # These statements ensure the amount of dribbles the user inputted is the same amount the df looks at
    return dribble["FG_PCT"].iloc[0] *100
    # Just like before we get the efg and how accurate the player was through the specific dribble amount is returned
def get_def_distance_percentage(df3,dist):
    if dist <= 2:
        distance = df3[5][df3[5]["CLOSE_DEF_DIST_RANGE"] == "0-2 Feet - Very Tight"]
    elif dist <= 4:
        distance = df3[5][df3[5]["CLOSE_DEF_DIST_RANGE"] == "2-4 Feet - Tight"]
    elif dist <= 6:
        distance = df3[5][df3[5]["CLOSE_DEF_DIST_RANGE"] == "4-6 Feet - Open"]
    else:
        distance = df3[5][df3[5]["CLOSE_DEF_DIST_RANGE"] == "6+ Feet - Wide Open"]
    return distance["FG_PCT"].iloc[0] * 100
    # Just like before we use if else statements to make sure the right df is being looked at, and like before we get the efg and how accurate the player was through different defender distances is returned
def get_shot_clock_percentage(df3, time):
    if time <= 4:
        clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "4-0 Very Late"]
    elif time <= 7:
        clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "7-4 Late"]
    elif time <= 15:
        clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "15-7 Average"]
    elif time <= 18:
        clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "18-15 Early"]
    elif time <= 22:
        clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "22-18 Very Early"]
    else:
        clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "24-22"]
    return clock["FG_PCT"].iloc[0] *100
# more or less same as above but with shot clock
# Notice how we're using different tables in df3 unlike df1 and 2, since it has multiple important tables to this project
def calculate_shot_rating(fg, fg1, poss_type, fg2, fg3, fg4):
    numerical_rating = (fg + fg1 + poss_type + fg2 + (1.25 * fg3) + fg4) / 6
    numerical_rating = numerical_rating / 10
    if numerical_rating <= 3:
        description = "Terrible Shot, what the hell is bro shooting"
    elif numerical_rating <= 4:
        description = "Poor Shot"
    elif numerical_rating <= 5:
        description = "Okay Shot"
    elif numerical_rating <= 6:
        description = "Solid Shot"
    elif numerical_rating <= 7:
        description = "Good Shot"
    elif numerical_rating <= 8:
        description = "Great Shot"
    else :
        description = "Elite Shot"
    return numerical_rating, description
def get_shot_rating(name, action, location, poss, drb, dist, time):

    df, df2, df3 = get_player_data(name, poss)

    fg = get_action_percentage(df, action)
    fg1 = get_location_percentage(df, location)
    poss_type = get_possession_percentage(df2, name)
    fg2 = get_dribble_amt_percentage(df3, drb)
    fg3 = get_def_distance_percentage(df3, dist)
    fg4 = get_shot_clock_percentage(df3, time)

    return calculate_shot_rating(
        fg,
        fg1,
        poss_type,
        fg2,
        fg3,
        fg4
    )