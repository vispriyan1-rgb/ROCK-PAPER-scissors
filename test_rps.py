def quincy(prev_play, counter=[0]):
    counter[0] += 1
    choices = ["R", "R", "P", "P", "S"]
    return choices[counter[0] % len(choices)]

def mrugesh(prev_opponent_play, opponent_history=[]):
    if prev_opponent_play == "":
        prev_opponent_play = "R"
    opponent_history.append(prev_opponent_play)
    last_ten = opponent_history[-10:]
    most_frequent = max(set(last_ten), key=last_ten.count) if last_ten else "R"
    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
    return ideal_response[most_frequent]

def kris(prev_opponent_play):
    if prev_opponent_play == "":
        prev_opponent_play = "R"
    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
    return ideal_response[prev_opponent_play]

def abbey(prev_opponent_play, opponent_history=[], play_order=[{
    "RR": 0, "RP": 0, "RS": 0, "PR": 0, "PP": 0, "PS": 0, "SR": 0, "SP": 0, "SS": 0,
}]):
    if not prev_opponent_play:
        prev_opponent_play = 'R'
    opponent_history.append(prev_opponent_play)
    last_two = "".join(opponent_history[-2:])
    if len(last_two) == 2:
        play_order[0][last_two] += 1
    potential_plays = [prev_opponent_play + "R", prev_opponent_play + "P", prev_opponent_play + "S"]
    sub_order = {k: play_order[0][k] for k in potential_plays if k in play_order[0]}
    prediction = max(sub_order, key=sub_order.get)[-1:] if sub_order else "R"
    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
    return ideal_response[prediction]

from RPS import player

def play(player1, player2, num_games):
    p1_prev = ""
    p2_prev = ""
    p1_wins = 0
    for _ in range(num_games):
        p1_move = player1(p2_prev)
        p2_move = player2(p1_prev)
        if (p1_move == "R" and p2_move == "S") or \
           (p1_move == "P" and p2_move == "R") or \
           (p1_move == "S" and p2_move == "P"):
            p1_wins += 1
        p1_prev = p1_move
        p2_prev = p2_move
    return p1_wins / num_games

print("Testing against Quincy:")
print("Quincy:", play(player, quincy, 1000))
print("\nTesting against Mrugesh:")
print("Mrugesh:", play(player, mrugesh, 1000))
print("\nTesting against Kris:")
print("Kris:", play(player, kris, 1000))
print("\nTesting against Abbey:")
print("Abbey:", play(player, abbey, 1000))
