import pandas as pd
import nba_api
name = str(input("Name a Current Nba Player:"))
action = str(input("Type the shot type:"))
location = str(input("Name the court location:"))
poss = str(input("Name the type of possession:"))
drb = int(input("Enter an amount of dribbles:"))
dist = int(input("Enter the distance of the closest defender: "))
time = int(input("How many seconds are on the shot clock: "))
from nba_api.stats.static import players
player = players.find_players_by_full_name(name)
from nba_api.stats.endpoints import commonplayerinfo
info = commonplayerinfo.CommonPlayerInfo(player[0]["id"])


from nba_api.stats.endpoints import shotchartdetail
shot = shotchartdetail.ShotChartDetail(
    team_id=0,
    player_id=player[0]["id"],
    season_nullable = "2025-26",
    season_type_all_star = "Regular Season",
    context_measure_simple = "FGA"
)
from nba_api.stats.endpoints import synergyplaytypes
plays= synergyplaytypes.SynergyPlayTypes(
    player_or_team_abbreviation="P",
    season="2025-26",
    season_type_all_star="Regular Season",
    per_mode_simple="PerGame",
    play_type_nullable = poss,
    type_grouping_nullable="Offensive"
)
from nba_api.stats.endpoints import playerdashptshots
details = playerdashptshots.PlayerDashPtShots(
    team_id=0,
    player_id = player[0]["id"],
    season = "2025-26",
    season_type_all_star = "Regular Season"
)
df = shot.get_data_frames()[0]
print(df["SHOT_ZONE_BASIC"].unique())
df2 = plays.get_data_frames()[0]
df3 = details.get_data_frames()
spec_playa = df2[df2["PLAYER_NAME"]==name]
# dribble amount shit
dribble = 0
if drb==0:
    dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "0 Dribbles"]
elif drb==1:
    dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "1 Dribble"]
elif drb==2:
    dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "2 Dribbles"]
elif 3 <= drb <= 6:
    dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "3-6 Dribbles"]
else:
    dribble = df3[3][df3[3]["DRIBBLE_RANGE"] == "7+ Dribbles"]
distance = 0
if dist<=2:
    distance = df3[5][df3[5]["CLOSE_DEF_DIST_RANGE"] == "0-2 Feet - Very Tight"]
elif dist<=4:
    distance = df3[5][df3[5]["CLOSE_DEF_DIST_RANGE"] == "2-4 Feet - Tight"]
elif dist<=6:
    distance = df3[5][df3[5]["CLOSE_DEF_DIST_RANGE"] == "4-6 Feet - Open"]
else:
    distance = df3[5][df3[5]["CLOSE_DEF_DIST_RANGE"] == "6+ Feet - Wide Open"]
clock = 0
if time<=4:
   clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "4-0 Very Late"]
elif time<=7:
    clock= df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "7-4 Late"]
elif time<=15:
    clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "15-7 Average"]
elif time<=18:
    clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "18-15 Early"]
elif time<=22:
    clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "22-18 Very Early"]
else:
    clock = df3[2][df3[2]["SHOT_CLOCK_RANGE"] == "24-22"]

#grouping the parameters

act = df[df["ACTION_TYPE"]==action]
loc = df[df["SHOT_ZONE_BASIC"]==location]
# percentage of said parameters
fg = (act["SHOT_MADE_FLAG"].mean()) *100
fg1 = (loc["SHOT_MADE_FLAG"].mean()) *100
poss_type = spec_playa["EFG_PCT"].iloc[0]
fg2 = dribble["FG_PCT"].iloc[0]
fg3 = distance["FG_PCT"].iloc[0]
fg4 = clock["FG_PCT"].iloc[0]
print(fg,fg1,poss_type,fg2,fg3,fg4, "%")
shot_rating  = (fg1+fg+(poss_type*100)+(fg2*100)+(fg3*100)+(fg4*100))/6
print(shot_rating)






































# print(df)
# print(df.columns)
# print(df.iloc[0])
# print(df["SHOT_ZONE_BASIC"].unique())
# print(df["ACTION_TYPE"].value_counts())
# print(df["SHOT_MADE_FLAG"].value_counts())
# print(df["EVENT_TYPE"].value_counts())
# df.columns = df.columns.str.upper() (this is for columns if u want)
