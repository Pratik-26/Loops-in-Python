# ----------------------------------------------------
# Activity 1 : Sum of Whole Numbers
# ----------------------------------------------------

# Ask the user to enter a number
n = int(input("Enter the number whose sum you want to find: "))

# Variable to store the sum
total = 0

# Loop from 1 to n
for i in range(1, n + 1):

    total = total + i

    print("Current Sum =", total)