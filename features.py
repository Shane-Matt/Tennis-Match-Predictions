#   Machine Learning Algorithm 

#Ranking diff, Surface win% diff, recent form diff, head to head diff, elo diff, experience diff, who won
import pandas as pd
from elo import sorted_matches, update_elo
from stats import calculate_surface_win_percentage, calculate_recent_form, calculate_head_to_head

elo_ratings ={}

#
surface_stats = {}

#optimising
recent_results = {}

#head to head
head_to_head_stats ={}

#experience diff adding
experience_stats = {}

starting_elo = 1500
feature_rows = []
match_number = 0


for index, row in sorted_matches.iterrows():
  winner = row["winner_name"].lower().strip()
  loser = row["loser_name"].lower().strip()

  surface = row["surface"]

  winner_rating = elo_ratings.get(winner, starting_elo)
  loser_rating = elo_ratings.get(loser, starting_elo)

  winner_rank = row["winner_rank"]
  loser_rank = row["loser_rank"]


# elo rating difference (pre match) + ranking diff
  if (match_number % 2 == 0):
      player1 = winner
      player2 = loser
      player1_won = 1

      player1_elo = winner_rating
      player2_elo = loser_rating

      player1_rank = winner_rank
      player2_rank = loser_rank

  else:
      player1 = loser
      player2 = winner
      player1_won = 0

      player1_elo = loser_rating
      player2_elo = winner_rating

      player1_rank = loser_rank
      player2_rank = winner_rank

#Trying to make code smoothger (certain surfaces)
  if winner not in surface_stats:
     surface_stats[winner] = {
        "Hard": {"wins": 0, "losses": 0},
        "Clay": {"wins": 0, "losses": 0},
        "Grass": {"wins": 0, "losses": 0}
     }

  if loser not in surface_stats:
       surface_stats[loser] = {
          "Hard": {"wins": 0, "losses": 0},
          "Clay": {"wins": 0, "losses": 0},
          "Grass": {"wins": 0, "losses": 0}
       }

#somoother code (just last 5 matches)
  if winner not in recent_results:
     recent_results[winner] = []

  if loser not in recent_results:
     recent_results[loser] = []


  #surface wins

  if surface in surface_stats[player1]:
   player1_surface_wins = surface_stats[player1][surface]["wins"]
   player1_surface_losses = surface_stats[player1][surface]["losses"]
   player2_surface_wins = surface_stats[player2][surface]["wins"]
   player2_surface_losses = surface_stats[player2][surface]["losses"]
  else:
   player1_surface_wins = 0
   player1_surface_losses = 0
   player2_surface_wins = 0
   player2_surface_losses = 0

  if player1_surface_wins + player1_surface_losses > 0:
     player1_surface_win_percentage = (player1_surface_wins/(player1_surface_wins + player1_surface_losses))* 100
  else:
     player1_surface_win_percentage = 50

  if player2_surface_wins + player2_surface_losses > 0:
     player2_surface_win_percentage = (player2_surface_wins/(player2_surface_wins + player2_surface_losses))* 100
  else:
     player2_surface_win_percentage = 50

  # surface win percentage
  past_matches = sorted_matches.iloc[:match_number]
  surface_win_percentage_diff = player1_surface_win_percentage - player2_surface_win_percentage


  #headtohead
  head_to_head_diff = calculate_head_to_head(player1, player2, past_matches)

  #experience diff
  if winner not in experience_stats:
     experience_stats[winner] = 0

  if loser not in experience_stats:
     experience_stats[loser] = 0

  player1_experience = experience_stats[player1]
  player2_experience = experience_stats[player2]

  experience_diff = player1_experience - player2_experience

  ##

  elo_diff = player1_elo - player2_elo
  
  rank_diff = player2_rank - player1_rank

  ##

  player1_recent_results = recent_results[player1]
  player2_recent_results = recent_results[player2]

  if len(player1_recent_results) > 0:
     player1_recent_form = (sum(player1_recent_results) / len(player1_recent_results)) *100
     
  else:
     player1_recent_form = 50

  if len(player2_recent_results) > 0:
     player2_recent_form = (sum(player2_recent_results) / len(player2_recent_results)) *100
     
  else:
     player2_recent_form = 50

  recent_form_diff = player1_recent_form - player2_recent_form
     

  match_features = {
     "elo_diff": elo_diff,
     "rank_diff": rank_diff,
     "surface_win_percentage_diff": surface_win_percentage_diff,
     "recent_form_diff": recent_form_diff,
     "head_to_head_diff": head_to_head_diff,
     "experience_diff": experience_diff,
     "player1_won": player1_won
  }
  feature_rows.append(match_features)

  #optimising
  recent_results[winner].append(1)
  recent_results[loser].append(0)

  if len(recent_results[winner]) > 5:
     recent_results[winner].pop(0)

  if len(recent_results[loser]) > 5:
     recent_results[loser].pop(0)

  #surface stats
  if surface in surface_stats[winner]:
   surface_stats[winner][surface]["wins"] += 1
   surface_stats[loser][surface]["losses"] += 1

  #performance
  experience_stats[winner] += 1
  experience_stats[loser] += 1
     

  new_winner_rating, new_loser_rating = update_elo(winner_rating, loser_rating)
  elo_ratings[winner] = new_winner_rating
  elo_ratings[loser] = new_loser_rating

  match_number += 1

features_df = pd.DataFrame(feature_rows)

print(features_df["rank_diff"].isna().sum())
print(sorted_matches["surface"].isna().sum())

print(features_df.tail())

#code is taking way too long to run, i need to make it more smoother, currently repeatedly scanning previous matches to calulate surface stats, recent form and head to head records
#so instead i can replace them with dictionaries that update after each match, introduce surface stats