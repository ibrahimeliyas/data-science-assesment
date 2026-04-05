# Counting vowelyt

# Ask the user to enter a string
text = input("Enter a string: ")

# Define all vowels (both lowercase and uppercase)
vowels = "aeiouAEIOU"

# Initialize a counter to 0
count = 0

# Loop through each character in the string
for char in text:
    
    # Check if the character is a vowel
    if char in vowels:
        
        # If yes, increase the count by 1
        count += 1

# Print the total number of vowels
print("Number of vowels:", count)