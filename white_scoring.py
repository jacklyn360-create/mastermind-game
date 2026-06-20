def score_white(code,guess,redlist):
    white_count = 0
    if len(code) != len(guess) or len(code) != len(redlist):
        return -1

    remaining_code = []
    remaining_guess = []

    for i in range(len(code)):
        if not redlist[i]:
            remaining_code.append(code[i])
            remaining_guess.append(guess[i])


    for i in range(len(remaining_guess)):
        done = False
        j = 0
        while j < len(remaining_code) and not done:
            if remaining_guess[i] == remaining_code[j]:
                white_count += 1
                remaining_code.remove(remaining_code[j])
                done = True
            else:
                j += 1

    return white_count
