import re

def palindrome(s):
    c = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
    
    return c == c[::-1]

s = input("Enter sentence: ")

if palindrome(s):
    print("The sentence is palindrome")
else:
    print("The sentence is not pallindrome")