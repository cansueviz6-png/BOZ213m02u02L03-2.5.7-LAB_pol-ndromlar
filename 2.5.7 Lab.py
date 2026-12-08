# Palindrome Checker
text = input("Enter a text: ")
# Remove spaces and ignore upper/lower case
text = text.replace(' ', '').upper()
# An empty string is not a palindrome
if len(text) > 0 and text == text[::-1]:
    print("It's a palindrome")
else:
    print("It's not a palindrome")
