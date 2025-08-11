morse_code = {"a": ".- ", "b": "-... ", "c": "-.-. ", "d": "-.. ", "e": ". ", "f": "..-. ", "g": "--. ", "h": ".... ",
              "i": ".. ", "j": ".--- ", "k": "-.- ", "l": ".-.. ", "m": "-- ", "n": "-. ", "o": "--- ", "p": ".--. ",
              "q": "--.- ", "r": ".-. ", "s": "... ", "t": "- ", "u": "..- ", "v": "...- ", "w": ".-- ", "x": "-..- ",
              "y": "-.-- ", "z": "--.. ", "1": ".---- ", "2": "..--- ", "3": "...-- ", "4": "...- ", "5": "..... ",
              "6": "-.... ", "7": "--... ", "8": "---.. ", "9": "----. ", "0": "----- ", " ": "/ "}
reverse_code = {value: key for key, value in morse_code.items()}


def encode(message):
    encoded_message = ""
    for char in message:
        try:
            encoded_message += morse_code[char]
        except KeyError:
            print("Enter a valid message (No Symbols)")
            return ""
    return encoded_message


def decode(message):
    decoded_message = ""
    for char in message.split(" "):
        char += " "
        try:
            decoded_message += reverse_code[char]
        except KeyError:
            print("Enter a valid message (Only dots '.' and dashes '-').")
            return ""
    return decoded_message


machine_on = True
print("Welcome to the morse code converter.")

while machine_on:
    choice = input("Would you like to encode or decode?\n").lower()
    if choice == "off":
        machine_on = False
    elif choice == "encode":
        msg = input("Enter your message (No Symbols):\n").lower()
        print(f"Here is your message: {encode(msg)}")
    elif choice == "decode":
        msg = input("Enter your message (No Symbols):\n").strip()
        print(f"Here is your message: {decode(msg)}")
    else:
        print("Enter a valid input.")
