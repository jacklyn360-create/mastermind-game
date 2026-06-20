import random

def new_code(filename,duplicates,n):
    file = open(filename)
    all_colours = []
    colours = []
    sum = 0
    duplicate = False

    for line in file:
        all_colours.append(line.strip())

    if (len(all_colours)) == 0 and n > 0:
        return False

    if duplicates == True:
        while sum < n:
            colours.append(all_colours[random.randint(0, len(all_colours)-1)])
            sum += 1

    elif duplicates == False:
        if n > len(all_colours):
            return False

        colour = all_colours[random.randint(0, len(all_colours)-1)]
        colours.append(colour)
        while len(colours) < n:
            colour = all_colours[random.randint(0, len(all_colours)-1)]
            for index in colours:
                if colour == index:
                    duplicate = True
            if duplicate == False:
                colours.append(colour)
                sum += 1
            duplicate = False

    file.close()
    return(colours)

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


