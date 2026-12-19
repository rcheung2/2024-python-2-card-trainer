# 2024-python-2-card-trainer
Originally an old project from September 2024, which was updated a few times over the years, and cleaned up a bit in December 2026 to upload to this repository. A few prior iterations of this project are included in the "old versions" folder. Images of the Properties windows for the main .py file from June 2026 and a few past iterations were added under archive-time-notes. The past iterations themselves are stored under "old versions". These old versions may have different key bindings from the final iteration shown in this repository and may depend on a different save file in ods or csv format (which is not included).

Screenshots of the program itself are included under "app-screenshots".

# Installation Instructions

Dependencies (Python modules you will need before running the program)
- Pandas, which comes with numpy
- pillow (for the PIL module)

After that, run the Python file using any method involving a Python interpreter that you prefer. Having a place to view outputs from print statements, such as a terminal, is useful for seeing your memorization times, but is not required.

# General Instructions

There are 3 stages: Preview Stage, Recall Stage, and Review Stage. They are pretty self-explanatory.
- Preview Stage: You will preview the card pairs, which you will recall later.
- Recall Stage: This is where you recall what you have memorized during the preview stage.
- Review Stage: Your inputs from the Recall Stage will be compared with the actual cards. There will be indicators to show whether you got the suit, rank, or both correct/incorrect.

Here is an example of what will happen during a standard gameplay loop:
- You will start with a banner for the Preview Stage. Press Space when you are ready to start.
- When you are finished previewing the cards, press Enter to bring up the Recall stage's banner. It will also print out your memorization time using a print statement, which you can view if it is running through IDLE, a terminal, etc. that can display them.
- You can start the Recall stage when you are ready using Space. After the Recall stage is finished, press Enter to bring up the Review stage's banner.
- After you bring up the Review Stage itself with Space, you can press Enter when you are done reviewing your attempt to go back to the Preview stage's banner.
- [You can then start another run. It will restart from the first step.]

More specific details on controls will be provided in the next section.

# Controls for Each Stage

When a banner is displayed, you can enter the stage described on it by pressing Space.

All three stages share the same navigation controls:
- Left/Right arrow to go to the previous/next card pair. Backspace will also go to the previous card pair.
- Ctrl/End to go to the first or last card in the entire card list. (the last card in the last deck)
- Page Up / Ctrl+Left to go to the previous deck, and Page Down / Ctrl+Right to go to the next deck. (it will always go to the first card in the deck you are navigating to)

Recall mode has some unique navigation properties:
 - Input keybindings will put their suits/ranks into the currently selected card in the active pair. (which is the one that is currently displayed with a green bar below it)
 - "[" and "]" are used to select the left/right card in the pair as the active card.
 - Space can be used to advance to the next card in the sequence, for convenience. (this allows better flow when inputting multiple cards in a row)

Input keybindings for Recall mode (The ideas for these keybinds were borrowed from one or more solver websites for various types of Solitaire, where cards are represented as AH, TD, 9C, 6D, etc. when typing them in. These keybindings seem standard across multiple websites, so learning them here may transfer over to them.):
- Numbers 2 to 9 will input their corresponding numbers.
- 10 is input with the T key.
- A, J, Q, K are input with the A, J, Q, and K keys.
- Suits are input with the S, H, C, and D keys, for Spades, Hearts, Clubs, and Diamonds.

# Settings (done through settings.txt)

Note: When changing settings in this file, avoid changing the line positions because the program will look for a specific line number to pull the settings out of it.

The card list length in pairs can be used to change the number of cards you will be given in each attempt. This will affect how long it takes for the decks to be randomized before the Preview Stage's banner shows up.

By default, the program will take into account which pairs you have not yet recalled correctly and will show them to you more often. To change this behavior, change the number under the "Percentage to take from first" line to 100 so it will pull pairs from the entire list regardless of what the save file says. (Setting it to 0 will take the minimum and is more likely to lead to you seeing each unique card pair, or rather recalling each pair correctly, a relatively uniform number of times)
- Note: even with it set to 100, the program will continue to keep track of the pairs you recall correctly in its save file.

The "Save file location" setting should generally be left alone unless there is a program in a different folder that will generate the save file. (the save file is used to tell the program which card pairs to select from, which can be useful for people with incomplete 2-card mnemonic systems.)
- You can reset the save file by downloading it from this repository and replacing it.

# Note about card randomization

This program randomizes cards using the pairs themselves rather than individual cards. It is highly unlikely for two identical pairs to appear in the same deck, but two identical cards may show up within that deck. This may not be as big of an issue with 2-card mnemonic systems but cause more repeats for 1-card systems.

# Other Notes

This was an archived project from my Desktop folder, and images of Properties windows were added for historical accuracy for timestamps under archive-time-notes.

# Card image credits

Credit to Byron Knoll for creating the card images used in this project.

The original post can be found here: https://byronknoll.blogspot.com/2011/03/vector-playing-cards.html
- The Google Code project linked in the post can be found here: https://code.google.com/archive/p/vector-playing-cards/
