import pandas as pd
import joblib
from datetime import datetime
#adding elo
from elo import calculate_win_probability, sorted_matches
from features import calculate_match_features


matches2024 = pd.read_csv("data/atp_matches_2024.csv")
matches2023 = pd.read_csv("data/atp_matches_2023.csv")
matches2022 = pd.read_csv("data/atp_matches_2022.csv")
matches2021 = pd.read_csv("data/atp_matches_2021.csv")
matches2020 = pd.read_csv("data/atp_matches_2020.csv")
combined_matches = pd.concat([matches2020, matches2021, matches2022, matches2023, matches2024])

#Trained machine model
saved_model = joblib.load("models/tennis_model.joblib")

model = saved_model["model"]
imputer = saved_model["imputer"]
scaler = saved_model["scaler"]
feature_columns = saved_model["feature_columns"]

# Look to learning-notes for initial learning of my code: i want to introduce two seperate players so can find win average
# between them on certain courts or in general and then change percentages against a certain player

available_players = set(combined_matches["winner_name"].str.lower().str.strip()) | (combined_matches["loser_name"].str.lower().str.strip())

player1 = input("Enter player 1's name: ").lower().strip()
player2 = input("Enter player 2's name: ").lower().strip()

if player1 not in available_players:
    print("Player 1 not in playerlist")
    raise SystemExit

if player2 not in available_players:
    print("Player 2 not in playerlist")
    raise SystemExit


surfaces = ["Hard", "Clay", "Grass"]

#Adding surface choice

prediction_surface = input("Please enter the court surface from: Hard, Clay, Grass: ").strip().capitalize()

if prediction_surface not in surfaces:
    print ("Court surface not available")
    raise SystemExit

match_features = calculate_match_features(player1, player2, prediction_surface)


combined_matches ["tourney_date"] = pd.to_datetime(
    combined_matches["tourney_date"].astype(str),
    format = "%Y%m%d"
)

combined_matches["year"] = combined_matches["tourney_date"].dt.year
combined_matches["month"] = combined_matches["tourney_date"].dt.month

while True:
    try:
        time_choice = int(input("Enter 1 for certain Year, 2 for certain Year and Month or 3 for all time history: "))

        if time_choice >=1 and time_choice <=3:
            break
        else:
            print("Please choose 1,2 or 3.")

    except ValueError:
        print("Please pick a valid number")


if time_choice == 1:
     while True:
            try:
                selected_year = int(input("Please select a year (2020-2024): "))

                if selected_year >= 2020 and selected_year <=2024:
                    break
                else:
                    print("Year not found. Please try again. ")

            except ValueError:
                print("Enter a valid year")
     filtered_matches = combined_matches[combined_matches["year"] == selected_year]
     print (f"\nHISTORICAL STATISTICS - {selected_year}")

elif time_choice == 2:
    while True:
          try:
              selected_year = int(input("Please select a year (2020-2024): "))
            
              if selected_year >= 2020 and selected_year <=2024:
                 break
              else:
                  print("Year not found. Please try again. ")
                                
          except ValueError:
              print("Enter a valid year")

    while True:
        try:
            month_name = input("Enter a month: ").capitalize()
            selected_month = datetime.strptime(month_name, "%B").month
            break
        except ValueError:
            print("Enter valid month")

    
    filtered_matches = combined_matches[(combined_matches["year"] == selected_year) & (combined_matches["month"] == selected_month)]
    print (f"\nHISTORICAL STATISTICS - {selected_month} {selected_year}")
    
elif time_choice == 3:
    filtered_matches = combined_matches
    print("\nHISTORICAL STATISTICS - 2020-2024")
else:
    print("Not a choice")
    raise SystemExit


total_player1_wins = len(filtered_matches[filtered_matches["winner_name"].str.lower() == player1])
total_player1_losses = len(filtered_matches[filtered_matches["loser_name"].str.lower() == player1])

total_player2_wins = len(filtered_matches[filtered_matches["winner_name"].str.lower() == player2])
total_player2_losses = len(filtered_matches[filtered_matches["loser_name"].str.lower() == player2])

if total_player1_wins + total_player1_losses > 0:

    player1_percentage = (total_player1_wins/ (total_player1_wins + total_player1_losses))*100
    print(player1, "Overall win percentage:", f"{player1_percentage:.2f}")


    for surface in surfaces:
        wins = (len(filtered_matches[(filtered_matches["surface"] == surface) & (filtered_matches["winner_name"].str.lower() == player1)]))
        losses = (len(filtered_matches[(filtered_matches["surface"] == surface) & (filtered_matches["loser_name"].str.lower() == player1)]))
       
        if wins + losses > 0:
            win_percentage = (wins/ (wins + losses))*100
            print(surface, f"{win_percentage:.2f}")
        else:
            print(surface, "No matches played")



else: 
    print("No matches were found in the selected time")
    raise SystemExit

if total_player2_wins + total_player2_losses > 0:

    player2_percentage = (total_player2_wins/ (total_player2_wins + total_player2_losses))*100
    print(player2, "Overall win percentage:", f"{player2_percentage:.2f}")


    for surface in surfaces:
        wins = (len(filtered_matches[(filtered_matches["surface"] == surface) & (filtered_matches["winner_name"].str.lower() == player2)]))
        losses = (len(filtered_matches[(filtered_matches["surface"] == surface) & (filtered_matches["loser_name"].str.lower() == player2)]))

        if wins + losses > 0:
            win_percentage = (wins/ (wins + losses))*100
            print(surface, f"{win_percentage:.2f}")
        else:
            print(surface, "No matches played")




if total_player1_wins + total_player1_losses + total_player2_wins + total_player2_losses > 0:


    total_headtohead_wins1 = (len(filtered_matches[(filtered_matches["winner_name"].str.lower() == player1) & (filtered_matches["loser_name"].str.lower() == player2)]))
    total_headtohead_wins2 = (len(filtered_matches[(filtered_matches["winner_name"].str.lower() == player2) & (filtered_matches["loser_name"].str.lower() == player1)]))
    print (player1, "against", player2,":", total_headtohead_wins1,":", total_headtohead_wins2)

    for surface in surfaces:
         wins_against1 = (len(filtered_matches[(filtered_matches["surface"] == surface) & (filtered_matches["winner_name"].str.lower() == player1) & (filtered_matches["loser_name"].str.lower() == player2)]))
         losses_against1 = (len(filtered_matches[(filtered_matches["surface"] == surface) & (filtered_matches["loser_name"].str.lower() == player1) & (filtered_matches["winner_name"].str.lower() == player2)]))
        
         if wins_against1 + losses_against1 > 0:
            win_against_percentage1 = (wins_against1 / (wins_against1 + losses_against1)) *100
            win_against_percentage2 = (losses_against1 / (wins_against1 + losses_against1)) *100
            print(surface, "Head to head win rate percentage: ", player1, f"{win_against_percentage1:.2f}", player2, f"{win_against_percentage2:.2f}")
         else:
            print(surface, "No matches played against")
        


else: 
    print("No matches were found in the selected time")
    raise SystemExit


#now to use my machine learning code

X_new = pd.DataFrame([match_features], columns = feature_columns)
X_new_imputed = imputer.transform(X_new)
X_new_scaled = scaler.transform(X_new_imputed)

#win prob
player1_probability = model.predict_proba(X_new_scaled)[0, 1]
player2_probability = 1 - player1_probability

#When i do this with the same 2 people but change which one is player2 i get a different percentage (not a big diff) 
#but to get rid of this change, i can take an average

reversed_features = calculate_match_features(player2, player1, prediction_surface)
X_reversed = pd.DataFrame([reversed_features], columns = feature_columns)
X_reversed_imputed = imputer. transform(X_reversed)
X_reversed_scaled = scaler. transform(X_reversed_imputed)

reversed_probability = model.predict_proba(X_reversed_scaled)[0, 1]
player1_probability = (player1_probability + (1 - reversed_probability)) / 2
player2_probability = 1 - player1_probability



print("\nMACHINE LEARNING PREDICTION - DATA THROUGH 2024")
print(player1, f"{player1_probability * 100:.2f}%")
print(player2, f"{player2_probability * 100:.2f}%")

#elo-only prediction

elo_player1_probability = 1 / (1 + 10 **(-match_features["elo_diff"] /400))
elo_player2_probability = 1 - elo_player1_probability

print("\nELO-ONLY PREDICTION")
print(player1, f"{elo_player1_probability * 100:.2f}%")
print(player2, f"{elo_player2_probability * 100:.2f}%")