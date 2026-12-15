# 2024-python-2-card-trainer
Originally an old project from 2024, cleaned up in 2026 for the upload. Intermediate iterations are included in the "old versions" folder. Images of the Properties windows for the .py file and a few past iterations were added under archive-time-notes. The past iterations themselves are stored under "old versions". These old versions may have different key bindings from the final iteration shown in this repository.

# Installation Instructions

Dependencies (modules you will need before running the program)
- Pandas, which comes with numpy
- pillow (for the PIL module)

After that, run the Python file using any method you prefer. Having a place to view outputs from print statements, such as a terminal, is useful for seeing your memorization times, but is not required.

# General Instructions

There are 3 stages: Preview Stage, Recall Stage, and Review Stage. They are pretty self-explanatory.
- Preview Stage: You will preview the card pairs, which you will recall later.
- Recall Stage: This is where you recall what you have memorized during the preview stage.
- Review Stage: Your inputs from the Recall Stage will be compared with the actual cards. There will be indicators to show whether you got the suit, rank, or both correct/incorrect.

Here is an example of what will happen during a standard gameplay loop:
- You will start with a banner for the Preview Stage. Press Space when you are ready to start.
- 

More specific details on controls will be provided in the next section.

# Controls for Each Stage

All banners will enter their respective stages after you press Space.

All three stages share the same navigation controls:
- Left/Right arrow to go to the previous/next card pair. Backspace will also go to the previous card pair.
- Ctrl/End to go to the first or last card in the entire card list. (the last card in the last deck)
- Page Up / Ctrl+Left to go to the previous deck, and Page Down / Ctrl+Right to go to the next deck. (it will always go to the first card in the deck you are navigating to)

# Card image credits

Credit to Byron Knoll for creating the card images used in this project.

The original post can be found here: https://byronknoll.blogspot.com/2011/03/vector-playing-cards.html
- The Google Code project linked in the post can be found here: https://code.google.com/archive/p/vector-playing-cards/
