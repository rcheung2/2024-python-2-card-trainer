#imports for time measurement

import time
global start_time

global attempt_counter
attempt_counter = 0

#old imports

from PIL import Image
import PIL.Image
import PIL.ImageTk
from tkinter import *

#the list generator

import pandas as pd
import numpy
import random

memo_system_list_name = "data\\memo system list.csv"
card_trainer_save_file_name = "data\\2-card trainer save file.csv"


with open("data\\settings.txt", "r") as f:
    readlines = f.readlines()
    card_list_length_in_pairs = int(readlines[1])
    percentile_to_take = int(readlines[6])

def read_ods():

    data = pd.read_csv(memo_system_list_name)

    while True:
        try:
            save = pd.read_csv(card_trainer_save_file_name)
            break
        except FileNotFoundError:
            regen_save_file()

    data_sum = sum(data["times seen"].tolist())
    save_sum = sum(save["times seen"].tolist())

    data_words = data["word/sound"].tolist()

    data = data[data['word/sound'] != int(0)]

    if save_sum > data_sum:

        save_times_seen = save["times seen"].tolist()

        times_seen = []

        for i in range(0, 2704):
            if not data_words[i] == int(0):
                times_seen.append(save_times_seen[i])

    else:

        times_seen = data["times seen"].tolist()

    card_pairs = data["card pair"].tolist()

    #this is just called "median" because it used to be just the median, but now it's any percentile
    median = numpy.percentile(times_seen, percentile_to_take)

    seen_already = []
    less_seen = []

    for i in range(0, len(card_pairs)):
        if times_seen[i] > median:
            seen_already.append(card_pairs[i])
        else:
            less_seen.append(card_pairs[i])

    return((seen_already, less_seen))

def gen_list(length):

    counter = length

    temp = read_ods()

    seen_already = temp[0]
    less_seen = temp[1]

    add_to_list = []

    cumulative_list = []
    
    #if length is high, clears temp and turns it into a merged list (for larger samples)
    if counter > (len(seen_already) + len(less_seen)):
        temp = []
        for item in seen_already:
            temp.append(item)
        for item in less_seen:
            temp.append(item)

    while counter > 0:
        if counter > (len(seen_already) + len(less_seen)):
            add_to_list = random.sample(temp, len(seen_already) + len(less_seen))
            for item in add_to_list:
                cumulative_list.append(item)
            add_to_list = []
            counter -= len(seen_already) + len(less_seen)
        elif counter > len(less_seen):
            temp = random.sample(seen_already, counter - len(less_seen))
            for item in less_seen:
                temp.append(item)
            add_to_list = random.sample(temp, counter)
            for item in add_to_list:
                cumulative_list.append(item)
            add_to_list = []
            counter = 0
        else:
            add_to_list = random.sample(less_seen, counter)
            for item in add_to_list:
                cumulative_list.append(item)
            add_to_list = []
            counter = 0
    return(cumulative_list)

def regen_save_file():

    #reads the entire dataset (in this case, no filtering needed)
    data = pd.read_csv(memo_system_list_name)

    #makes a new save file
    data.to_csv(card_trainer_save_file_name, columns = ["card pair", "times seen"], index = False)

def write_count_to_ods(list):
    #in the final version, it is intended to go through both the guess and card lists and add everything that matches to a temporary list, which will then be put through this function

    #reads the entire dataset (in this case, no filtering needed)
    data = pd.read_csv(card_trainer_save_file_name)

    #intended function: it will go through everything in the given list, increment the dataframe values, then save it to the file
    for item in list:
        data.loc[data["card pair"] == item, "times seen"] += 1

    #saves the data to the file
    data.to_csv(card_trainer_save_file_name, columns = ["card pair", "times seen"], index = False)
    
def get_correct_pairs_for_ods(card_pairs_generated, guess_list):
    temp_list = []
    for i in range(0, len(card_pairs_generated)):
        if card_pairs_generated[i] == guess_list[i]:
            temp_list.append(card_pairs_generated[i])

    return temp_list

#the string slicer

def string_slicer(string):
    counter = 0
    current_value = []

    easy_append = "O 2 3 4 5 6 7 8 9 A J Q K ♤ ♡ ♧ ◇ D".split(" ")

    length = len(string)

    while counter < length:
        if string[counter] == " ":
            counter += 1
        elif string[counter] in easy_append:
            current_value.append(string[counter])
            counter += 1
        elif string[counter] == "1":
            current_value.append(string[counter:counter+2])
            counter += 2

    return current_value

#interpreters to get the image names for the display

def card_interpreter(current_value):
    card_dict = {
        "O" : "blank_of_",
        "10" : "10_of_",
        "2" : "2_of_",
        "3" : "3_of_",
        "4" : "4_of_",
        "5" : "5_of_",
        "6" : "6_of_",
        "7" : "7_of_",
        "8" : "8_of_",
        "9" : "9_of_",
        "A" : "ace_of_",
        "J" : "jack_of_",
        "Q" : "queen_of_",
        "K" : "king_of_",
        "♤" : "spades.png",
        "♡" : "hearts.png",
        "♧" : "clubs.png",
        "◇" : "diamonds.png",
        "D" : "blanks.png"
        }
    card_list = []
    for item in current_value:
        card_list.append(card_dict[item])

    return (card_list[0] + card_list[1], card_list[2] + card_list[3])

def guess_interpreter(current_value):
    card_dict = {
        "O" : "blank_left.png",
        "D" : "blank_right.png",
        "10" : "10.png",
        "2" : "2.png",
        "3" : "3.png",
        "4" : "4.png",
        "5" : "5.png",
        "6" : "6.png",
        "7" : "7.png",
        "8" : "8.png",
        "9" : "9.png",
        "A" : "ace.png",
        "J" : "jack.png",
        "Q" : "queen.png",
        "K" : "king.png",
        "♤" : "spades.png",
        "♡" : "hearts.png",
        "♧" : "clubs.png",
        "◇" : "diamonds.png"
        }
    card_list = []
    for item in current_value:
        card_list.append(card_dict[item])

    return (card_list)

def string_unslicer(current_value):
    return (current_value[0] + current_value[1] + " " + current_value[2] + current_value[3])


#copied functions for image concatenation
def concat_h(im1, im2):
    dst = PIL.Image.new('RGB', (im1.width + im2.width, im1.height))
    dst.paste(im1, (0, 0))
    dst.paste(im2, (im1.width, 0))
    return dst

def concat_v(im1, im2):
    dst = PIL.Image.new('RGB', (im1.width, im1.height + im2.height))
    dst.paste(im1, (0, 0))
    dst.paste(im2, (0, im1.height))
    return dst

def leading_zeroes(number, digits):
    temp_number = str(number)
    for i in range(digits - len(temp_number)):
        temp_number = "0" + temp_number
    return temp_number

#the number display component

def number_display():

    #number images are concatenated from left to right internally

    number1 = view_position

    number2 = len(card_list)-1 - view_position
    
    current_deck = int((number1 // 26) + 1)
    decks = int((number1 + number2 + 1)/ 26)
    current_card = int((number1 % 26) + 1)

    display_number = leading_zeroes(current_deck, 3) + leading_zeroes(decks, 3) + leading_zeroes(current_card, 2)
    
    for i in range(len(display_number)):
        if i == 0:
            image = PIL.Image.open("images\\num_banner\\decknumber.png")
        elif i == 3:
            image = concat_h(image, PIL.Image.open("images\\num_banner\\of.png"))
        elif i == 6:
            image = concat_h(image, PIL.Image.open("images\\num_banner\\card.png"))
        
        if i > 2 and i < 6:
            #black number
            image = concat_h(image, PIL.Image.open("images\\num_black\\"+display_number[i]+".png"))
        else:
            image = concat_h(image, PIL.Image.open("images\\num_red\\"+display_number[i]+".png"))
            
    '''
    #old code

    display2 = str(number2)
    for digit in range(len(display2)-1, -1, -1):
        if digit == len(display2)-1:
            image = PIL.Image.open("images\\num_red\\"+display2[digit]+".png")
        else:
            temp_image = concat_h(PIL.Image.open("images\\num_red\\"+display2[digit]+".png"), image)
            image = temp_image

    for i in range(0, 12-len(display2)):
        temp_image = concat_h(PIL.Image.open("images\\num_red\\"+"0.png"), image)
        image = temp_image
    
    display1 = str(number1)
    for digit in range(len(display1)-1, -1, -1):
        temp_image = concat_h(PIL.Image.open("images\\num_black\\"+display1[digit]+".png"), image)
        image = temp_image

    for i in range(0, 12-len(display1)):
        temp_image = concat_h(PIL.Image.open("images\\num_black\\"+"0.png"), image)
        image = temp_image
    '''

    return image

def review_display(card_pair, guess, mode):
    if mode == "review":
        image = PIL.Image.open("images\\review_blanks\\side_blank.png")

        card_pair_list = guess_interpreter(string_slicer(card_pair))
        guess_list = guess_interpreter(string_slicer(guess))
        display_list = []

        for i in range(0, 4):

            if card_pair_list[i] == guess_list[i]:
                display_list.append("images\\review_correct\\" + guess_list[i])
            else:
                display_list.append("images\\review_incorrect\\" + guess_list[i])

        temp_image = concat_h(image, PIL.Image.open(display_list[0]))
        image = concat_h(temp_image, PIL.Image.open(display_list[1]))

        temp_image = concat_h(image, PIL.Image.open("images\\review_blanks\\center_blank.png"))

        image = concat_h(temp_image, PIL.Image.open(display_list[2]))
        temp_image = concat_h(image, PIL.Image.open(display_list[3]))

        image = concat_h(temp_image, PIL.Image.open("images\\review_blanks\\side_blank.png"))
    else:
        #if it is memo or recall mode, it will display the previous and next guesses/cards
        #first pair
        if view_position == 0:
            image = PIL.Image.open("images\\review_blanks\\double_blank.png")
        else:
            display_list = guess_interpreter(string_slicer(card_pair))
            
            temp_image = PIL.Image.open("images\\recall_previews\\" + display_list[0])
            image = concat_h(temp_image, PIL.Image.open("images\\recall_previews\\" + display_list[1]))
            temp_image = concat_h(image, PIL.Image.open("images\\recall_previews\\" + display_list[2]))
            image = concat_h(temp_image, PIL.Image.open("images\\recall_previews\\" + display_list[3]))

        temp_image = concat_h(image, PIL.Image.open("images\\review_blanks\\middle_blank.png"))

        #second pair
        if view_position == len(card_list)-1:
            image = concat_h(temp_image, PIL.Image.open("images\\review_blanks\\double_blank.png"))
        else:
            image = temp_image
            display_list = guess_interpreter(string_slicer(guess))
            
            temp_image = concat_h(image,PIL.Image.open("images\\recall_previews\\" + display_list[0]))
            image = concat_h(temp_image, PIL.Image.open("images\\recall_previews\\" + display_list[1]))
            temp_image = concat_h(image, PIL.Image.open("images\\recall_previews\\" + display_list[2]))
            image = concat_h(temp_image, PIL.Image.open("images\\recall_previews\\" + display_list[3]))

    return image
        

def cards_display():
    global view_position
    global mode
    if mode == "recall":
        cards_list = card_interpreter(string_slicer(guess_list[view_position]))
    else:
        cards_list = card_interpreter(string_slicer(card_list[view_position]))

    image = concat_h(PIL.Image.open("images\\card_images\\"+cards_list[0]), PIL.Image.open("images\\card_images\\"+cards_list[1]))

    if view_position == 0:
        temp_image = concat_h(PIL.Image.open("images\\card_images\\spacer_blank.png"), image)
    else:
        temp_image = concat_h(PIL.Image.open("images\\card_images\\spacer_left.png"), image)

    if view_position == len(card_list)-1:
        image = concat_h(temp_image, PIL.Image.open("images\\card_images\\spacer_blank.png"))
    else:
        image = concat_h(temp_image, PIL.Image.open("images\\card_images\\spacer_right.png"))
        
    return image

def indicator_display(mode, left_card_selected):
    if mode == "recall":
        if left_card_selected == True:
            image1 = PIL.Image.open("images\\card_images\\selection_indicator_left.png")
            image2 = PIL.Image.open("images\\card_images\\selection_unselected.png")
        else:
            image1 = PIL.Image.open("images\\card_images\\selection_unselected.png")
            image2 = PIL.Image.open("images\\card_images\\selection_indicator_right.png")
            
    else:
        image1 = PIL.Image.open("images\\card_images\\selection_unselected.png")
        image2 = PIL.Image.open("images\\card_images\\selection_unselected.png")

    return concat_h(image1, image2)


def image_set(number_display, review_display, cards_display, indicator_display):
    
    image = concat_v(number_display, review_display)
    temp_image = concat_v(image, cards_display)
    image = concat_v(temp_image, indicator_display)

    return image

#non-keybinded function defining ends here

#functions that are dedicated to keybinds start here

def change_mode():
    global mode
    global mode_changeable
    global view_position
    global left_card_selected
    if mode_changeable == True:
        if mode == "memo":
            #score output
            global start_time
            time_output = time.time() - start_time
            
            global attempt_counter
            attempt_counter += 1
            
            print("Attempt " + str(attempt_counter) + ": " + str(int(numpy.ceil(time_output*1000))/1000) + " seconds")
            #old function
            view_position = 0
            left_card_selected = True
            mode = "recall"
            mode_changeable = False
            
        elif mode == "recall":
            view_position = 0
            left_card_selected = True
            mode = "review"
            mode_changeable = False
        else:

            #show the saving banner
            mode = "saving"
            banner_up()
            root.update()

            #save the data

            global card_list
            global guess_list

            write_count_to_ods(get_correct_pairs_for_ods(card_list, guess_list))

            #show the loading banner

            mode = "loading"
            banner_up()
            root.update()

            #raw copy of the startup script

            pair_list = read_ods()

            view_position = 0

            mode_changeable = False

            global mode_banner_up
            mode_banner_up = True

            card_list = gen_list(card_list_length_in_pairs)

            guess_list = []
            for item in card_list:
                guess_list.append("OD OD")
                
            global current_card
            current_card = string_slicer(card_list[view_position])

            global value_to_change_to
            value_to_change = "null"

            #new values

            left_card_selected = True

            global current_active_guess
            current_active_guess = string_slicer(guess_list[view_position])

            global navigation_buttons_enabled
            navigation_buttons_enabled = True

            
            #changes the mode
            view_position = 0
            left_card_selected = True
            mode = "memo"
            mode_changeable = False

    banner_up()

def banner_up():
    global mode
    pil_image = PIL.Image.open("images\\mode_indicators\\" + mode + ".png")
    global image
    image = PIL.ImageTk.PhotoImage(pil_image)
    imagesprite = canvas.create_image(400,245,image=image)
    global mode_banner_up
    mode_banner_up = True

def mode_changeable_true():
    global mode_banner_up
    global mode

    #set the start time to the current time (for scoring)
    global start_time
    start_time = time.time()

    #old function continues
    if mode_banner_up == True:
        global mode_changeable
        mode_changeable = True
        mode_banner_up = False
        reload()
    elif mode == "recall":
        global left_card_selected
        if left_card_selected == True:
            select_right_card()
        else:
            right_arrow()

def right_arrow():
    global mode_banner_up
    global view_position
    if not view_position == len(card_list)-1 and mode_banner_up == False:
        view_position += 1
        global left_card_selected
        left_card_selected = True
        reload_navigation()

def left_arrow():
    global mode_banner_up
    global view_position
    if not view_position == 0 and mode_banner_up == False:
        view_position -= 1
        global left_card_selected
        left_card_selected = False
        reload_navigation()

def end_key():
    global mode_banner_up
    global view_position
    if mode_banner_up == False:
        view_position = len(card_list)-1
        global left_card_selected
        left_card_selected = False
        reload_navigation()

def home_key():
    global mode_banner_up
    global view_position
    if mode_banner_up == False:
        view_position = 0
        global left_card_selected
        left_card_selected = True
        reload_navigation()

#input keys
#value commands
def value_to_spades():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "♤"
        reload_card_values()

def value_to_hearts():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "♡"
        reload_card_values()

def value_to_clubs():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "♧"
        reload_card_values()

def value_to_diamonds():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "◇"
        reload_card_values()

def value_to_10():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "10"
        reload_card_values()

def value_to_2():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "2"
        reload_card_values()

def value_to_3():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "3"
        reload_card_values()

def value_to_4():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "4"
        reload_card_values()

def value_to_5():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "5"
        reload_card_values()

def value_to_6():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "6"
        reload_card_values()

def value_to_7():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "7"
        reload_card_values()

def value_to_8():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "8"
        reload_card_values()

def value_to_9():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "9"
        reload_card_values()

def value_to_A():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "A"
        reload_card_values()

def value_to_J():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "J"
        reload_card_values()

def value_to_Q():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "Q"
        reload_card_values()

def value_to_K():
    global mode
    if mode == "recall":
        global value_to_change_to
        value_to_change_to = "K"
        reload_card_values()

def reload_card_values():
    global mode
    global value_to_change_to
    global current_active_guess
    global guess_list
    global view_position

    current_active_guess = string_slicer(guess_list[view_position])
    
    if not mode == "recall":
        value_to_change_to = "null"
    else:
    
        if value_to_change_to in "A 2 3 4 5 6 7 8 9 10 J Q K":
            if left_card_selected == True:
                current_active_guess[0] = value_to_change_to
            else:
                current_active_guess[2] = value_to_change_to
        else:
            if left_card_selected == True:
                current_active_guess[1] = value_to_change_to
            else:
                current_active_guess[3] = value_to_change_to
        guess_list[view_position] = string_unslicer(current_active_guess)
    reload_navigation()

def select_left_card():
    global left_card_selected
    left_card_selected = True
    reload()

def select_right_card():
    global left_card_selected
    left_card_selected = False
    reload()

def reload_navigation():
    global mode
    
    if mode == "recall":
        global guess_list
        global view_position
        current_active_guess = string_slicer(guess_list[view_position])
    reload()

def backspace_function():
    global mode_banner_up
    global mode
    if mode == "recall":
        global left_card_selected
        if left_card_selected == False:
            select_left_card()
        else:
            left_arrow()

def previous_deck():
    global mode_banner_up
    global view_position
    deck_number = int((view_position - (view_position % 26))/26)
    global left_card_selected
    if mode_banner_up == False:
        if not deck_number == 0:
            view_position = (deck_number-1) * 26
            left_card_selected = False
            reload_navigation()
        else:
            view_position = 0
            left_card_selected = False
            reload_navigation()

def next_deck():
    global mode_banner_up
    global view_position
    deck_number = int((view_position - (view_position % 26))/26)

    last_deck = int((len(card_list) - (len(card_list) % 26))/26)

    if len(card_list) > last_deck * 26:
        last_deck += 1

    global left_card_selected
    if mode_banner_up == False:
        if deck_number < last_deck-1:
            deck_number += 1
        else:
            deck_number = last_deck - 1
        view_position = deck_number * 26
        left_card_selected = True
        reload_navigation()

#sets up the canvas size
root = Tk()
root.geometry('800x490')
canvas = Canvas(root,width=799,height=489)
canvas.pack()

#the binds for navigating
root.bind("<Return>", lambda x: change_mode()) #changes the mode if it is changeable
root.bind("<space>", lambda x: mode_changeable_true()) #sets mode_changeable to True
root.bind("<Tab>", lambda x: mode_changeable_true()) #sets mode_changeable to True
root.bind("<BackSpace>", lambda x: backspace_function()) #backspace feature to go back a card, opposite of space

root.bind("<Prior>", lambda x: previous_deck()) #pagedown bind to previous deck
root.bind("<Next>", lambda x: next_deck()) #pagedown bind to next deck
root.bind("<Control-Left>", lambda x: previous_deck()) #ctrl left bind to previous deck
root.bind("<Control-Right>", lambda x: next_deck()) #ctrl right bind to next deck

root.bind("=", lambda x: right_arrow()) #goes to the next card in the list
root.bind("-", lambda x: left_arrow()) #goes to the previous card in the list
root.bind("<Right>", lambda x: right_arrow()) #goes to the next card in the list
root.bind("<Left>", lambda x: left_arrow()) #goes to the previous card in the list
root.bind("<Home>", lambda x: home_key()) #goes to the beginning of the card list
root.bind("<End>", lambda x: end_key()) #goes to the end of the card list

root.bind("[", lambda x: select_left_card()) #select left side card in the pair during recall
root.bind("]", lambda x: select_right_card()) #select right side card in the pair during recall

#the binds for recall mode only (copy paste this and add the uppercase variants later for letters affected by caps lock)
root.bind("t", lambda x: value_to_10()) #set value to 10
root.bind("2", lambda x: value_to_2()) #set value to 2
root.bind("3", lambda x: value_to_3()) #set value to 3
root.bind("4", lambda x: value_to_4()) #set value to 4
root.bind("5", lambda x: value_to_5()) #set value to 5
root.bind("6", lambda x: value_to_6()) #set value to 6
root.bind("7", lambda x: value_to_7()) #set value to 7
root.bind("8", lambda x: value_to_8()) #set value to 8
root.bind("9", lambda x: value_to_9()) #set value to 9

root.bind("T", lambda x: value_to_10()) #set value to 10

root.bind("a", lambda x: value_to_A()) #set value to A
root.bind("j", lambda x: value_to_J()) #set value to J
root.bind("q", lambda x: value_to_Q()) #set value to Q
root.bind("k", lambda x: value_to_K()) #set value to K

root.bind("A", lambda x: value_to_A()) #set value to A
root.bind("J", lambda x: value_to_J()) #set value to J
root.bind("Q", lambda x: value_to_Q()) #set value to Q
root.bind("K", lambda x: value_to_K()) #set value to K

root.bind("S", lambda x: value_to_spades()) #set suit to spades
root.bind("H", lambda x: value_to_hearts()) #set suit to hearts
root.bind("C", lambda x: value_to_clubs()) #set suit to clubs
root.bind("D", lambda x: value_to_diamonds()) #set suit to diamonds

root.bind("s", lambda x: value_to_spades()) #set suit to spades
root.bind("h", lambda x: value_to_hearts()) #set suit to hearts
root.bind("c", lambda x: value_to_clubs()) #set suit to clubs
root.bind("d", lambda x: value_to_diamonds()) #set suit to diamonds

#the reload function is to reload the image

def reload():
    global mode
    global left_card_selected
    indicator_display_1 = indicator_display(mode, left_card_selected)

    if mode == "memo":
        if view_position == 0:
            review_display_1 = review_display(card_list[view_position],card_list[view_position+1], mode)
        elif view_position == len(card_list)-1:
            review_display_1 = review_display(card_list[view_position-1],card_list[view_position], mode)
        else:
            review_display_1 = review_display(card_list[view_position-1],card_list[view_position+1], mode)
    if mode == "recall":
        if view_position == 0:
            review_display_1 = review_display(guess_list[view_position],guess_list[view_position+1], mode)
        elif view_position == len(card_list)-1:
            review_display_1 = review_display(guess_list[view_position-1],guess_list[view_position], mode)
        else:
            review_display_1 = review_display(guess_list[view_position-1],guess_list[view_position+1], mode)
    if mode == "review":
        review_display_1 = review_display(card_list[view_position],guess_list[view_position], mode)
    
    pil_image = image_set(number_display(),review_display_1,cards_display(), indicator_display_1)
    global image
    image = PIL.ImageTk.PhotoImage(pil_image)
    imagesprite = canvas.create_image(400,245,image=image)

#main part begins here, declare the globals

pair_list = read_ods()

global view_position
view_position = 0

global mode_changeable
mode_changeable = False

global mode_banner_up
mode_banner_up = True

global mode
mode = "memo"

pil_image = PIL.Image.open("images\\mode_indicators\\" + mode + ".png")
global image
image = PIL.ImageTk.PhotoImage(pil_image)
imagesprite = canvas.create_image(400,245,image=image)

card_list = gen_list(card_list_length_in_pairs)

global guess_list
guess_list = []
for item in card_list:
    guess_list.append("OD OD")
    
global current_card
current_card = string_slicer(card_list[view_position])

global value_to_change_to
value_to_change = "null"

#new values

global left_card_selected
left_card_selected = True

global current_active_guess
current_active_guess = string_slicer(guess_list[view_position])

global navigation_buttons_enabled
navigation_buttons_enabled = True

#just root.mainloop, which signifies the end of the active code
root.mainloop()
