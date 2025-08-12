# def reverse_string(k):
#     return k[::-1]
# string = 'how to reverse a string'
# reversed_string = reverse_string(string)
# print(reversed_string)

# This is a reusable function since the string is not defined inside the function
def reverse_string(k):
    reversed_k = ''
    for char in k:
        reversed_k = char + reversed_k
    return reversed_k
string = 'how to reverse a string'
reversed_string = reverse_string(string)
print(reversed_string)

# String isn't hardcoded and will accept any string or list
# def reverse_sequence(seq):
#     is_string = isinstance(seq, str)
#     fixed = [char for char in seq if str(char).isalnum()]
#     reversed_seq = fixed[::-1]
#     if is_string:
#         return ''.join(reversed_seq)
#     else:
#         return reversed_seq
# print(reverse_sequence('how to reverse a string!'))