
def encrypt(message, shift):
    result = ""

    for char in message.upper():
        if char.isalpha():
            position = ord(char) - ord('A')
            new_position = (position + shift) % 26
            result += chr(new_position + ord('A'))
        else:
            result += char

    return result


def decrypt(message, shift):
    return encrypt(message, -shift)


print("===== CAESAR CIPHER =====")
print("1. Encryption")
print("2. Decryption")

choice = input("Enter your choice (1 or 2): ")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    encrypted = encrypt(message, shift)
    print("Encrypted message:", encrypted)

elif choice == "2":
    decrypted = decrypt(message, shift)
    print("Decrypted message:", decrypted)

else:
    print("Invalid choice!")

