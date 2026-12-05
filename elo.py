import pandas as pd

matches2024 = pd.read_csv("data/atp_matches_2024.csv")
matches2023 = pd.read_csv("data/atp_matches_2023.csv")
matches2022 = pd.read_csv("data/atp_matches_2022.csv")
matches2021 = pd.read_csv("data/atp_matches_2021.csv")
matches2020 = pd.read_csv("data/atp_matches_2020.csv")
combined_matches = pd.concat([matches2020, matches2021, matches2022, matches2023, matches2024], ignore_index=True)


#Need elo ratings to be in order though of when matches are played at, as this changes elo, (when no order "sinners" elo = 1993.49, with round order went to 1999.64 )
#print(combined_matches["round"].unique())
#['F', 'SF', 'QF', 'RR', 'R16', 'R32', 'R128', 'R64', 'BR']
#RR, R128, R64, R32, R16, QF, SF, BR, F

round_order = {
   "RR": 1,
   "R128": 2,
   "R64": 3,
   "R32": 4,
   "R16": 5,
   "QF": 6,
   "SF": 7,
   "BR": 8,
   "F": 9,
}

combined_matches["round_number"] = combined_matches["round"].map(round_order)
sorted_matches = combined_matches.sort_values(["tourney_date", "tourney_id", "round_number"])
sorted_matches = sorted_matches.reset_index(drop=True)


#Create elo dictionary, to then make each player have a elo

elo_ratings ={}
starting_elo = 1500

#General concept
# search players rating, give default if isnt in dictionsary
#sinner_elo = elo_ratings.get("Jannik Sinner", starting_elo)
#Storing data in dictionary
#elo_ratings["Jannik Sinner"] = sinner_elo

#Standard elo formula for expected probability of winning
# prob_sinner_win = (1/ (1 + (10**((alcaraz_elo - sinner_elo)/400))))

#If someone wins a match we also need to update their elo
#new = old + certain rating adjustment factor(actual result - expected prob of winning)
# where we can say 0 = loss and 1 = win for actual result
#new_sinner_elo = sinner_elo + (x (1 - prob_sinner_win))
#new_alcaraz_elo = alcaraz_elo + (x (0 - (1 - prob_sinner_win)))

#But I need to do hundreds of games with multiple people (use def)

def calculate_win_probability(rating1, rating2):
   probability = (1/ (1 + (10**((rating2 - rating1)/400))))
   return probability

def update_elo(winner_rating, loser_rating):
    expected_win = calculate_win_probability(winner_rating, loser_rating)
    new_winner_rating = winner_rating + (16 * (1 - expected_win))
    new_loser_rating = loser_rating +(16 * (0 - (1 -expected_win)))
    return new_winner_rating, new_loser_rating


for index, row in sorted_matches.iterrows():
  winner = row["winner_name"].lower().strip()
  loser = row["loser_name"].lower().strip()
  winner_rating = elo_ratings.get(winner, starting_elo)
  loser_rating = elo_ratings.get(loser, starting_elo)
  new_winner_rating, new_loser_rating = update_elo(winner_rating, loser_rating)
  elo_ratings[winner] = new_winner_rating
  elo_ratings[loser] = new_loser_rating