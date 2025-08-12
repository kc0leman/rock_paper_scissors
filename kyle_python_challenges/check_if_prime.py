# def is_prime(k):
#     if k <= 1:
#         return False
#     if k == 2:
#         return True
#     for i in range(2, k):
#         if k % i == 0:
#             return False
#     return True


# Only looping up to the square root
# def is_prime(k):
#     if k <= 1:
#         return False
#     if k == 2:
#         return True
#     i = 2
#     while i * i <= k:
#         if k  % 1 == 0:
#             return False
#         i += 1
#     return True


# Function to return all prime numbers up to a given number
# def is_prime(k):
#     if k <= 1:
#         return False
#     if k == 2:
#         return True
#     i = 2
#     while i * i <= k:
#         if k % i == 0:
#             return False
#         i += 1
#         return True
#     def primes_up_to(k):
#         primes = []
#         for number in range(2, k + 1):
#             if is_prime(number):
#                 primes.append(number)
#             return primes


# Accept user input and check multiple numbers in one run
# def is_prime(k):
#     if k <= 1:
#         return False
#     if k == 2:
#         return True
#     for i in range(2, k):
#         if k % i == 0:
#             return False
#     return True
# def get_numbers_from_user():
#     user_input = input("Enter numbers separated by spaces: ")
#     numbers_as_strings = user_input.split()
#     numbers = [int(num) for num in numbers_as_strings]
#     return numbers
# numbers = get_numbers_from_user()
# for num in numbers:
#     if is_prime(num):
#         print(f"{num} is prime.")
#     else:
#         print(f"{num} is not prime.")


# Save all prime results to a file
# def is_prime(k):
#     if k <= 1:
#         return False
#     for i in range(2,k):
#         if k % 1 == 0:
#             return False
#         return True
# with open('prime_numbers.txt', 'w') as file: # use 'with open' to avoid having to close the file
#     for number in range(1,100):
#         if is_prime(number):
#             file.write(f'{number}\n')


# Combined Steps
def is_prime(k):
    if k <= 1:
        return False
    for i in range(2, int(k ** 0.5) + 1): 
        if k % i == 0:
            return False
    return True
def get_primes_up_to(limit): # limit = the largest number you want to check for primes; sets an upper boundary in a loop or calculation
    primes = []
    for num in range(2, limit + 1):
        if is_prime(num):
            primes.append(num)
    return primes
user_input = input("Enter numbers separated by spaces: ")
numbers = [int(num) for num in user_input.split()]
all_primes = []
for number in numbers:
    primes = get_primes_up_to(number)
    print(f"Primes up to {number}: {primes}")
    all_primes.extend(primes)
all_primes = sorted(set(all_primes))
with open("primes.txt", "w") as file:
    for prime in all_primes:
        file.write(f"{prime}\n")


# Optimized Original
# def is_prime(k):
#     if k <= 1:
#         return False
#     if k == 2:
#         return True
#     for i in range(2, int(k ** 0.5) + 1): # This loop is used to check if k is divisible by any number from 2 up to √k (square root of k)
#         if k % i == 0:
#             return False
#     return True  

