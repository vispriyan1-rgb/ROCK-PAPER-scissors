# RPS.py

def player(prev_play, opponent_history=[], my_history=[], strategy_scores=[0,0,0,0], strategy_guesses=["R","R","R","R"], abbey_play_order=[{}], quincy_play_order=[{}]):
    """
    An ensemble player that keeps track of the predictions of multiple strategies
    specifically designed to counter the FCC bots, and plays the move suggested
    by the strategy with the highest success rate.
    """
    if prev_play == "":
        opponent_history.clear()
        my_history.clear()
        for i in range(4):
            strategy_scores[i] = 0
            strategy_guesses[i] = "R"
        abbey_play_order[0] = { "RR": 0, "RP": 0, "RS": 0, "PR": 0, "PP": 0, "PS": 0, "SR": 0, "SP": 0, "SS": 0 }
        quincy_play_order[0].clear()
        my_history.append("R")
        return "R"
        
    opponent_history.append(prev_play)
    
    # Update scores of strategies based on their previous guesses
    for i in range(4):
        if strategy_guesses[i] == prev_play:
            strategy_scores[i] += 1
            
    # Strategy 0: Quincy counter (predict opponent using 5-gram of opponent history)
    n = 5
    if len(opponent_history) >= n:
        last_n = "".join(opponent_history[-n:])
        quincy_play_order[0][last_n] = quincy_play_order[0].get(last_n, 0) + 1
        
    quincy_guess = "P"
    if len(opponent_history) >= n - 1:
        last_n_minus_1 = "".join(opponent_history[-(n-1):])
        max_count = -1
        for m in ["R", "P", "S"]:
            pattern = last_n_minus_1 + m
            count = quincy_play_order[0].get(pattern, 0)
            if count > max_count:
                max_count = count
                quincy_guess = m
    strategy_guesses[0] = quincy_guess
    
    # Strategy 1: Kris counter
    my_last_move = my_history[-1]
    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
    kris_guess = ideal_response[my_last_move] # what Kris plays
    strategy_guesses[1] = kris_guess
    
    # Strategy 2: Mrugesh counter
    last_ten_my = my_history[-10:]
    if last_ten_my:
        most_frequent_my = max(set(last_ten_my), key=last_ten_my.count)
    else:
        most_frequent_my = "R"
    mrugesh_guess = ideal_response[most_frequent_my]
    strategy_guesses[2] = mrugesh_guess
    
    # Strategy 3: Abbey counter
    # Abbey updates its play_order using my_history
    if len(my_history) >= 2:
        last_two_my = "".join(my_history[-2:])
        abbey_play_order[0][last_two_my] = abbey_play_order[0].get(last_two_my, 0) + 1
        
    potential_plays = [my_last_move + "R", my_last_move + "P", my_last_move + "S"]
    sub_order = {k: abbey_play_order[0][k] for k in potential_plays if k in abbey_play_order[0]}
    if sub_order:
        abbey_prediction_of_me = max(sub_order, key=sub_order.get)[-1:]
    else:
        abbey_prediction_of_me = "R"
    abbey_guess = ideal_response[abbey_prediction_of_me]
    strategy_guesses[3] = abbey_guess
    
    # Pick the best strategy
    best_strategy_idx = strategy_scores.index(max(strategy_scores))
    best_guess = strategy_guesses[best_strategy_idx] # what we think opponent will play
    
    my_move = ideal_response[best_guess]
    my_history.append(my_move)
    return my_move
