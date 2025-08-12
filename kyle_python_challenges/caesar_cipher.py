# def caesar_cipher(text, shift):
#     result = ""
#     for char in text:
#         if char.isalpha():
#             # Determine if uppercase or lowercase to set base
#             if char.isupper():
#                 base = ord('A')
#             else:
#                 base = ord('a')
            
#             # Shift character and wrap around alphabet with modulo 26
#             shifted = (ord(char) - base + shift) % 26
#             result += chr(base + shifted)
#         else:
#             # Non-alphabetical characters stay the same
#             result += char
#     return result

# print(caesar_cipher("Lok'tar ogar!", 3))
# print(caesar_cipher("zug, zug.", -3))

def caesar_cipher(text, shift):
    result = ""
    shift = shift % 26  # Normalize shift to handle large or negative values
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26
            result += chr(base + shifted)
        else:
            result += char
    return result

def decode_caesar_cipher(text, shift):
    # Decoding by shifting in the opposite direction
    return caesar_cipher(text, -shift)

def main():
    text = input("Enter the text to encode: ")
    
    while True:
        try:
            shift = int(input("Enter the shift value (can be a negative integer): "))
            break
        except ValueError:
            print("Please enter a valid integer.")

    encoded = caesar_cipher(text, shift)
    print("\nEncoded message:")
    print(encoded)

    decoded = decode_caesar_cipher(encoded, shift)
    print("\nDecoded message (for verification):")
    print(decoded)

    # Save encoded message to a file
    with open("encoded_message.txt", "w", encoding="utf-8") as file:
        file.write(encoded)
    print("\nEncoded message saved to 'encoded_message.txt'")

if __name__ == "__main__":
    main()