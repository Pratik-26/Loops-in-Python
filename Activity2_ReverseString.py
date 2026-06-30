# ----------------------------------------------------
# Activity 2 : Reverse a String
# ----------------------------------------------------

# Ask user for input
text = input("Enter a word or sentence: ")

# Empty string
reverse = ""

# Reverse using for loop
for letter in text:

    reverse = letter + reverse

print()

print("Original String :", text)
print("Reversed String :", reverse)