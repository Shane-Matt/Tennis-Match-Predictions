import pandas as pd
from datetime import datetime
#adding elo
from elo import elo_ratings, starting_elo, calculate_win_probability

matches2024 = pd.read_csv("data/atp_matches_2024.csv")
matches2023 = pd.read_csv("data/atp_matches_2023.csv")
matches2022 = pd.read_csv("data/atp_matches_2022.csv")
matches2021 = pd.read_csv("data/atp_matches_2021.csv")
matches2020 = pd.read_csv("data/atp_matches_2020.csv")
combined_matches = pd.concat([matches2020, matches2021, matches2022, matches2023, matches2024])


#print("Total matches:", len(matches))

#print(matches[["winner_name", "loser_name", "surface"]].head())

# Now i want to filter, and count wins of certain players to then make a win percentage of any certain player
#print(len(matches[matches["winner_name"] == "Jannik Sinner"]))  gets me total wins
#wins = (len(matches[matches["winner_name"] == "Jannik Sinner"]))
#losses = (len(matches[matches["loser_name"] == "Jannik Sinner"]))
#win_percentage = (wins / (wins+losses))*100
#print(win_percentage)

#Certain courts: 
# hard_wins = (len(matches[(matches["winner_name"] == "Jannik Sinner") & (matches["surface"] == "Hard")]))
# hard_losses = (len(matches[(matches["loser_name"] == "Jannik Sinner") & (matches["surface"] == "Hard")]))
# hard_win_percentage = (hard_wins / (hard_wins+hard_losses))*100

# Introduce loops
#players = ["Jannik Sinner", "Carlos Alcaraz", "Novak Djokovic"]
#for player in players:
 #   print(player)

#General concept of what will happen, plus checks if hey have any matches played so no error occurs
#surfaces = ["Hard", "Clay", "Grass"]
#for surface in surfaces:
#    wins = (len(matches[(matches["surface"] == surface) & (matches["winner_name"] == "Jannik Sinner")]))
#    losses = (len(matches[(matches["surface"] == surface) & (matches["loser_name"] == "Jannik Sinner")]))
#if wins + losses > 0:
#    win_percentage = (wins / (wins+losses))* 100
#    print(surface, win_percentage)
#else:
#    print("No matches won or lost")

# But now i want it so anyone can put in any name [input]

#player = input("Enter player name: ")
#surfaces = ["Hard", "Clay", "Grass"]
#for surface in surfaces:
#    wins = (len(matches[(matches["surface"] == surface) & (matches["winner_name"] == player)]))
#    losses = (len(matches[(matches["surface"] == surface) & (matches["loser_name"] == player)]))
#    if wins + losses > 0:
#        win_percentage = (wins / (wins+losses))* 100
#        print(surface, win_percentage)
#    else:
#        print(surface, "No matches won or lost")

# Now have any player name, if name isnt in the csv, return error answer, also calculates percentage of win in each court
#
# player = input("Enter player name: ")
# total_wins = len(matches[(matches["winner_name"] == player)])
# total_losses = len(matches[(matches["loser_name"] == player)])
# surfaces = ["Hard", "Clay", "Grass"]

#if total_wins + total_losses > 0:
#    for surface in surfaces:
#        wins = (len(matches[(matches["surface"] == surface) & (matches["winner_name"] == player)]))
#        losses = (len(matches[(matches["surface"] == surface) & (matches["loser_name"] == player)]))
#
#        if wins + losses > 0:
#            win_percentage = (wins/ (wins + losses))*100
#            print(surface, win_percentage)
#        else:
#            print(surface, "No matches played")
#
#else: 
#    print("Player not found")



# I also wanted to include what can input certain year or every year
# print(combined_matches.columns)
# print(combined_matches["tourney_date"].head()) - dates stored in YYYYMMDD formatting

#Convert integers into dates, when doing this it showed up as a warning, so i have to convert integers to strings first, hence add astype(str)

#player = input("Enter player name: ").lower().strip()
#surfaces = ["Hard", "Clay", "Grass"]
#
#
#combined_matches ["tourney_date"] = pd.to_datetime(
#    combined_matches["tourney_date"].astype(str),
#    format = "%Y%m%d"
#)
#
##Now make the choice 
#
#combined_matches["year"] = combined_matches["tourney_date"].dt.year
#combined_matches["month"] = combined_matches["tourney_date"].dt.month
#
#
#while True:
#    try:
#        time_choice = int(input("Enter 1 for certain Year, 2 for certain Year and Month or 3 for all time history: "))
#
#        if time_choice >=1 and time_choice <=3:
#            break
#        else:
#            print("Please choose 1,2 or 3.")
#
#    except ValueError:
#        print("Please pick a valid number")
#
#
#if time_choice == 1:
#     while True:
#            try:
#                selected_year = int(input("Please select a year (2020-2024): "))
#
#                if selected_year >= 2020 and selected_year <=2024:
#                    break
#                else:
#                    print("Year not found. Please try again. ")
#
#            except ValueError:
#                print("Enter a valid year")
#     filtered_matches = combined_matches[combined_matches["year"] == selected_year]
#
#elif time_choice == 2:
#    while True:
#          try:
#              selected_year = int(input("Please select a year (2020-2024): "))
#            
#              if selected_year >= 2020 and selected_year <=2024:
#                 break
#              else:
#                  print("Year not found. Please try again. ")
#                                
#          except ValueError:
#              print("Enter a valid year")
#
#    while True:
#        try:
#            month_name = input("Enter a month: ").capitalize()
#            selected_month = datetime.strptime(month_name, "%B").month
#            break
#        except ValueError:
#            print("Enter valid month")

    
#    filtered_matches = combined_matches[(combined_matches["year"] == selected_year) & (combined_matches["month"] == selected_month)]
#    
#elif time_choice == 3:
#    filtered_matches = combined_matches
#    print("All time history selected")
#else:
#    print("Not a choice")
#    raise SystemExit


#Introducing filtered player stats again but now using entire 5 year dataset


#total_wins = len(filtered_matches[filtered_matches["winner_name"].str.lower() == player])
#total_losses = len(filtered_matches[filtered_matches["loser_name"].str.lower() == player])
#
#if total_wins + total_losses > 0:
#    for surface in surfaces:
#        wins = (len(filtered_matches[(filtered_matches["surface"] == surface) & (filtered_matches["winner_name"].str.lower() == player)]))
#        losses = (len(filtered_matches[(filtered_matches["surface"] == surface) & (filtered_matches["loser_name"].str.lower() == player)]))
#
#        if wins + losses > 0:
#            win_percentage = (wins/ (wins + losses))*100
#            print(surface, f"{win_percentage:.2f}")
#        else:
#            print(surface, "No matches played")

#else: 
#    print("No matches were found in the selected time")
#    raise SystemExit


# But now i want to introduce two seperate players so can find win average between them on certain courts or in general and then change percentages against a certain player

player1 = input("Enter player 1's name: ").lower().strip()
player2 = input("Enter player 2's name: ").lower().strip()

#elo adding
#player1_elo = elo_ratings.get(player1, starting_elo)
#player2_elo = elo_ratings.get(player2, starting_elo)
#win prob
#player1_win_prob = calculate_win_probability(player1_elo, player2_elo)
#player2_win_prob = 1 - player1_win_prob

surfaces = ["Hard", "Clay", "Grass"]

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
    
elif time_choice == 3:
    filtered_matches = combined_matches
    print("All time history selected")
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
