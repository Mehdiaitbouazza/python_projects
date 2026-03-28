#                        $$\   $$\           $$\                           
#                        \__|  $$ |          $$ |                          
# $$$$$$\$$$$\   $$$$$$\  $$\ $$$$$$\         $$$$$$$\   $$$$$$\  $$\   $$\ 
# $$  _$$  _$$\  \____$$\ $$ |\_$$  _|$$$$$$\ $$  __$$\ $$  __$$\ $$ |  $$ |
# $$ / $$ / $$ | $$$$$$$ |$$ |  $$ |  \______|$$ |  $$ |$$ /  $$ |$$ |  $$ |
# $$ | $$ | $$ |$$  __$$ |$$ |  $$ |$$\       $$ |  $$ |$$ |  $$ |$$ |  $$ |
# $$ | $$ | $$ |\$$$$$$$ |$$ |  \$$$$  |      $$$$$$$  |\$$$$$$  |\$$$$$$  |
# \__| \__| \__| \_______|\__|   \____/       \_______/  \______/  \______/ 
#***************************************************************************

import random #import the library that contain the function 'random'

print("Hi! Welcome to the Number Guessing Game.\nYou have 7 chances to guess the number. Let's start!\n") #welcome message.

print("Enter the range of the guessing game,\nthe bigger the range is, the harder it gets.\n")
low = int (input("enter the lower bound:")) #The lower boundary.
high = int (input("enter the upper bound:")) #The upper boundary.

#let the computer guese a random digit.
rnum = random.randint(low, high)

print(f"You have 7 chances to find the lucky number between {low} and {high}") # game instruction.

ch = 1 #chances countre
while ch <= 7:
    ge = int (input("Enter the number:")) 
    if ge > rnum:
        print("lower.")
    elif ge < rnum:
        print("higher.")
    else:
        print(f'Correct! The number is {rnum}. You guessed it in {ge} attempts.')
        break #stop the loop if the user fond the number.
    ch += 1

# Game over message if the user lost.
if ch == 8 and  ge != rnum:
    print("sorry you lost :<")