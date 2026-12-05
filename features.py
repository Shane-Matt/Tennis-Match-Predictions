#   Machine Learning Algorithm 

#Ranking diff, Surface win% diff, recent form diff, head to head diff, elo diff, experience diff, who won
import pandas as pd
from elo import sorted_matches, update_elo
#from stats import calculate_surface_win_percentage, calculate_recent_form, calculate_head_to_head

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
  #past_matches = sorted_matches.iloc[:match_number]
  surface_win_percentage_diff = player1_surface_win_percentage - player2_surface_win_percentage


  #headtohead

  if winner not in head_to_head_stats:
     head_to_head_stats[winner] = {}

  if loser not in head_to_head_stats:
     head_to_head_stats[loser] = {}

  player1_head_to_head_wins = head_to_head_stats[player1].get(player2, 0)
  player2_head_to_head_wins = head_to_head_stats[player2].get(player1, 0)

  head_to_head_diff = player1_head_to_head_wins - player2_head_to_head_wins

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
     "tourney_date": row["tourney_date"],
     "player1": player1,
     "player2": player2,
     "surface": surface,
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

  #head to head
  head_to_head_stats[winner][loser] = head_to_head_stats[winner].get(loser, 0) + 1

  #performance
  experience_stats[winner] += 1
  experience_stats[loser] += 1
     

  new_winner_rating, new_loser_rating = update_elo(winner_rating, loser_rating)
  elo_ratings[winner] = new_winner_rating
  elo_ratings[loser] = new_loser_rating

  match_number += 1

features_df = pd.DataFrame(feature_rows)


#print(features_df["rank_diff"].isna().sum())
#print(sorted_matches["surface"].isna().sum())
#print(features_df.tail())
#print(features_df.isna().sum())
#print(features_df["tourney_date"].is_monotonic_increasing)

#code is taking way too long to run, i need to make it more smoother, currently repeatedly scanning previous matches to calulate surface stats, recent form and head to head records
#so instead i can replace them with dictionaries that update after each match, introduce surface stats

#tourneydate introuduced for training a model, validating it and then testing


#Now for my predict.py for any particular 2 matches

def get_latest_rank(player):
   for _, row in sorted_matches.iloc[::-1].iterrows():
      winner = row["winner_name"].lower().strip()
      loser = row["loser_name"].lower().strip()

      if winner == player and pd.notna(row["winner_rank"]):
         return row["winner_rank"]

      if loser == player and pd.notna(row["loser_rank"]):
         return row["loser_rank"]

   return float("nan")

#6 features for new match
def calculate_match_features(player1, player2, surface):

    #elo
    player1_elo = elo_ratings.get(player1, starting_elo)
    player2_elo = elo_ratings.get(player2, starting_elo)

    elo_diff = player1_elo - player2_elo

    #rank
    player1_rank = get_latest_rank(player1)
    player2_rank = get_latest_rank(player2)

    rank_diff = player2_rank - player1_rank

   #surface win diff
    def surface_percentage(player):
       stats = surface_stats.get(player, {}).get(surface, {"wins": 0, "losses": 0})
       wins = stats["wins"]
       losses = stats["losses"]

       if wins + losses > 0:
          return (wins /(wins + losses)) *100
       return 50

    surface_win_percentage_diff = (surface_percentage(player1) - surface_percentage(player2))

    #recent form diff

    def recent_form(player):
       results = recent_results.get(player, [])

       if len(results) > 0:
          return (sum(results) / len(results))*100

       return 50

    recent_form_diff = recent_form(player1) - recent_form(player2)

    #head2head diff

    player1_head2head = head_to_head_stats.get(player1, {}).get(player2, 0)
    player2_head2head = head_to_head_stats.get(player2, {}).get(player1, 0)

    head_to_head_diff = player1_head2head - player2_head2head

    #exper diff

    experience_diff = (experience_stats.get(player1, 0) - experience_stats.get(player2, 0))

    return {
       "elo_diff": elo_diff,
       "rank_diff": rank_diff,
       "surface_win_percentage_diff": surface_win_percentage_diff,
       "recent_form_diff": recent_form_diff,
       "head_to_head_diff": head_to_head_diff,
       "experience_diff": experience_diff,
    }