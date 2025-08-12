# original
def find_max(numbers):
    # start with the first number as the current maximum
    max_num = numbers[0]
    
    # loop through each number in the list
    for num in numbers:
        # If the current number is greater than max_num, update max_num
        if num > max_num:
            max_num = num
            
    # after checking all numbers, return the largest found
    return max_num

# test
print(find_max([2, 6, 3, 1, 7, 9]))        # output: 9
print(find_max([-11, -3, -6, -2]))          # output: -2
print(find_max([2.3, 3.4, 4.5, 5.6, 6.7])) # output: 6.7
print(find_max([33]))                        # output: 33


# combined steps
def find_max(numbers):
    if not numbers:
        raise ValueError("The list is empty. Cannot find max value.")
    
    max_num = numbers[0]
    max_index = 0
    
    i = 1
    while i < len(numbers):
        if numbers[i] > max_num:
            max_num = numbers[i]
            max_index = i
        i += 1
    
    return max_num, max_index


# test
print(find_max([2, 6, 3, 1, 7, 9]))          # output: (9, 5)
print(find_max([-11, -3, -6, -2]))            # output: (-2, 3)
print(find_max([2.3, 3.4, 4.5, 5.6, 6.7]))   # output: (6.7, 4)
print(find_max([33]))                          # output: (33, 0)
print(find_max([-5, 0, 5, -10, 10]))          # output: (10, 4)