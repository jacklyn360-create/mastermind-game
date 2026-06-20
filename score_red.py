def score_red(code,guess):
    colour_match = []
    num_correct = 0

    if len(code) != len(guess):
        return num_correct-1, colour_match

    for i in range(len(code)):
        if code[i] == guess[i]:
            colour_match.append(True)
            num_correct += 1
        else:
            colour_match.append(False)
    return num_correct, colour_match

