import random

def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    # First move → random
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    # Count frequency of opponent moves
    move_counts = {
        "R": opponent_history.count("R"),
        "P": opponent_history.count("P"),
        "S": opponent_history.count("S")
    }

    # Predict most frequent move
    predicted_move = max(move_counts, key=move_counts.get)

    # Counter moves
    counter = {"R": "P", "P": "S", "S": "R"}

    # Pattern detection (last 3 moves)
    if len(opponent_history) >= 6:
        last_pattern = opponent_history[-3:]
        pattern_found = False

        for i in range(len(opponent_history) - 3):
            if opponent_history[i:i+3] == last_pattern:
                next_move = opponent_history[i+3]
                predicted_move = next_move
                pattern_found = True
                break

    return counter[predicted_move]
