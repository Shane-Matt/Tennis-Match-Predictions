def calculate_surface_win_percentage(player, surface, past_matches):
    wins = (len(past_matches[(past_matches["surface"] == surface) & (past_matches["winner_name"].str.lower() == player)]))
    losses = (len(past_matches[(past_matches["surface"] == surface) & (past_matches["loser_name"].str.lower() == player)]))
    if wins + losses > 0:
         win_percentage = (wins/ (wins + losses))*100
         return win_percentage
    else:
        return 50
    

def calculate_recent_form(player, past_matches):
    player_matches = past_matches[((past_matches["winner_name"].str.lower() == player)| (past_matches["loser_name"].str.lower() == player))]
    recent_matches = player_matches.tail(5)
    recent_wins = len(recent_matches[(recent_matches["winner_name"].str.lower() == player)])
    recent_losses = len(recent_matches[(recent_matches["loser_name"].str.lower() == player)])
    if recent_wins + recent_losses > 0:
        recent_form_win_percentage = (recent_wins/(recent_wins+recent_losses))*100
        return recent_form_win_percentage
    else:
        return 50

def calculate_head_to_head(player1, player2, past_matches):
    player1_head_to_head_wins = len(past_matches[(past_matches["winner_name"].str.lower() == player1) & (past_matches["loser_name"].str.lower() == player2)])
    player2_head_to_head_wins = len(past_matches[(past_matches["winner_name"].str.lower() == player2) & (past_matches["loser_name"].str.lower() == player1)])
    head_to_head_diff = player1_head_to_head_wins - player2_head_to_head_wins
    return head_to_head_diff
