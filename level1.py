# Reverse string

# Ask the user to enter a string
text = input("Enter a string: ")

# Reverse the string using slicing
# [::-1] means start from the end and move backwards
reversed_text = text[::-1]

# Print the reversed string
print("Reversed string:", reversed_text)