"""
ENG1P13: Assignment 3 - Mastermind

Jacklyn Liu, 400632146, McMaster University, 2025

This program implements functions for the game Mastermind, including
generating a secret colour code and scoring guesses. It reads available
colours from a file, supports optional duplicate colours, and returns False
if a valid code cannot be created. The program also calculates red tokens
(exact matches) and white tokens (correct colour, wrong position) for a
player's guess.
"""
import random

## print_signature function

def print_signature():
    """
    Prints the author's name, student ID, course, instructor, and term.

    Parameters:
        None

    Returns:
        None

    Outputs:
        - Prints a formatted line containing personal and course information.
    """

    print("\nJacklyn Liu, 400632146 Engineering 1, ENG 1P13: Integrated Cornerstone Design Projects in Engineering, Sam Scott, Fall 2024")

## new_code function

def new_code(filename,duplicates,n):

    """
    Generates a Mastermind code from colours in a file, returning False if a valid code cannot be produced.

    Parameters:
        filename (str): Name of the file containing available colours.
        duplicates (bool): Whether or not duplicates are allowed when generating list.
        n (int): Length of list generated.

    Returns:
        list: A list of colours forming the code.
        bool: False if list cannot be generated.

    Outputs:
        None
    """

    all_colours = [] # list to store all colours read from the file
    colours = [] # list to store the final generated code
    sum = 0 # counter for number of colours added
    duplicate = False

    # open the file containing colour options
    file = open(filename)

    # read each line from the file, remove whitespace, and add to all_colours
    for line in file:
        all_colours.append(line.strip())

    # if the file is empty and n > 0, it's impossible to generate a code
    if (len(all_colours)) == 0 and n > 0:
        return False

    # case 1: Duplicates are allowed
    if duplicates == True:
        while sum < n:
            # randomly select a colour from all_colours and add to colours
            colours.append(all_colours[random.randint(0, len(all_colours)-1)])
            sum += 1 # increment the counter

    # case 2: Duplicates are not allowed
    elif duplicates == False:
        # impossible to generate a code if requested length exceeds available colours
        if n > len(all_colours):
            return False

        # add the first randomly chosen colour to start the list
        colour = all_colours[random.randint(0, len(all_colours)-1)]
        colours.append(colour)

        # keep adding colours until the code reaches length n
        while len(colours) < n:

            colour = all_colours[random.randint(0, len(all_colours)-1)]

            # check if the colour is already in the list
            for index in colours:
                if colour == index:
                    duplicate = True

            # only add colour to the list if duplicate is False
            if duplicate == False:
                colours.append(colour)
                sum += 1 # increment counter

            duplicate = False

    file.close()

    # return the generated code
    return(colours)

## score_red function

def score_red(code,guess):

    """
    Calculates the number of red tokens in a Mastermind guess and identifies exact matches.

    Parameters:
        code (list): The secret Mastermind code
        guess (list): The player's guesses

    Returns:
        int: The number of pegs that are the correct colour in the correct position.
        list: A list of booleans indicating which positions were exact matches.

    Outputs:
        None
    """
    # list to track which positions are exact matches (red tokens)
    colour_match = []

    # counter for the number of exact matches
    num_correct = 0

    # if the guess length doesn't match the code length, return -1 and empty list
    if len(code) != len(guess):
        return num_correct-1, colour_match

    # loop through each position in the code
    for i in range(len(code)):

        # exact match: add True and increment counter
        if code[i] == guess[i]:
            colour_match.append(True)
            num_correct += 1

        # not an exact match: add False
        else:
            colour_match.append(False)

    # return the number of exact matches and the list of booleans
    return num_correct, colour_match

## score_white function

def score_white(code,guess,redlist):
    """
    Calculates the number of white tokens in a Mastermind guess, representing
    pegs that are the correct colour but in the wrong position.

    Parameters:
        code (list): The secret Mastermind code.
        guess (list): The player's guess.
        redlist (list): A list of booleans indicating exact matches (red tokens).

    Returns:
        int: The number of pegs that are correct in colour but in the wrong position,
             or -1 if input lengths are inconsistent.

    Outputs:
        None
    """

    # counter for white tokens (correct colour, wrong position)
    white_count = 0

    # check for invalid input lengths
    if len(code) != len(guess) or len(code) != len(redlist):
        return -1

    # lists to hold remaining pegs that were not exact matches
    remaining_code = []
    remaining_guess = []

    # filter out pegs that were exact matches (red tokens)
    for i in range(len(code)):
        if not redlist[i]:
            remaining_code.append(code[i])
            remaining_guess.append(guess[i])

    # compare remaining guesses to remaining code to find white tokens
    for i in range(len(remaining_guess)):
        done = False
        j = 0
        while j < len(remaining_code) and not done:

            # found a match: increment white_count and remove matched peg
            if remaining_guess[i] == remaining_code[j]:
                white_count += 1
                remaining_code.remove(remaining_code[j])
                done = True # stop checking this guess
            else:
                j += 1 # move to next peg in remaining_code

    # return the total number of white tokens
    return white_count


