# Original
# def is_palindrome(k):
#     k = k.lower()
#     normalize = ''
#     for char in k:
#         if char.isalnum():
#             normalize += char
#     reversed_str = normalize[::-1]
#     return normalize == reversed_str
# print(is_palindrome('racecar'))
# print(is_palindrome('Hello, world!'))
# print(is_palindrome('Live on evasions? No, I save no evil.'))

# Original Best Practice
# def is_palindrome(k):
    # normalize = ''.join(char.lower() for char in k if char .isalnum())
    # reversed_str = normalize[::-1]
    # return normalize == reversed_str
# print(is_palindrome('racecar'))
# print(is_palindrome('Hello, world!'))
# print(is_palindrome('Live on evasions? No, I save no evil.'))

# Remove all non-alphanumeric characters 
# import re

# def is_palindrome(k):
    # normalize = re.sub(r'[^a-zA-Z0-9]', '', k).lower()
    # reversed_str = normalize[::-1]
    # return normalize == reversed_str
# print(is_palindrome('racecar'))
# print(is_palindrome('Hello, world!'))
# print(is_palindrome('Live on evasions? No, I save no evil.'))

# Check if a number is a palindrome
# import re

# def is_palindrome(value):
    # k = str(value)
    # normalize = re.sub(r'[^a-zA-Z0-9]', '', k).lower()
    # reversed_str = normalize[::-1]
    # return normalize == reversed_str
# print(is_palindrome('racecar'))
# print(is_palindrome('Hello, world!'))
# print(is_palindrome('Live on evasions? No, I save no evil.'))

# Return a message instead of boolean

# def is_palindrome(value):
#     k = str(value)
#     reversed_k = k[::-1]
#     if k == reversed_k:
#         return 'Yes, it is a palindrome!'
#     else:
#         return 'No, it is not a palindrome!'
# print(is_palindrome(12321))
# print(is_palindrome(1234567890))

# All steps combined
import re

def is_palindrome(k):
    original = str(k)
    normalize = re.sub(r'[^A-Za-z0-9]', '', original.lower())
    if normalize == normalize[::-1]:
        return f"Yes, it is a palindrome!"
    else:
        return f"No, it is not a palindrome!"
print(is_palindrome('racecar'))
print(is_palindrome('Hello, world!'))
print(is_palindrome('Live on evasions? No, I save no evil.'))
print(is_palindrome(12321))
print(is_palindrome(1234567890))