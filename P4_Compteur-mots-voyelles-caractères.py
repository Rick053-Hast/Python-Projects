def V_Counter(sentence):
    vowels_list = list("aeyuioAEYUIO")
    vowels = 0
    for i in sentence:
        if i in vowels_list:
            vowels += 1

    print(f"Your sentence contains {vowels} vowels")


def W_Counter(sentence):
    words = len(sentence)
    print(f"Your sentence contains {words} words")


def C_Counter(sentence):
    character = len("".join(sentence))
    print(f"Your sentence contains {character} Characters\n")


def VWC_Counter():
    print("\n", "-"*70)
    while True:
        try:
            UserSentence = input("Enter yout sentence: ").title()
            if UserSentence == "":
                raise ValueError
        except ValueError:
            print("ERROR: Enter anything!!")
            continue

        else:
            break

    vowels_sentence = UserSentence.strip()

    char_sentence = word_sentence = UserSentence.split()

    print("\n", "-"*70)
    V_Counter(vowels_sentence)
    W_Counter(word_sentence)
    C_Counter(char_sentence)
    menu()


def menu():
    print("\n", "-"*70)
    print("\n===== welcome in the vwc(vowels-words-characters) counter =====")
    menu_dict = {1: "Use the VWC counter", 2: "Leave"}
    for i, vwc in menu_dict.items():
        print(f"{i}: {vwc}")

    while True:
        try:
            UserChoice = int(input("\nEnter your choice here: "))
            if UserChoice not in menu_dict:
                raise ValueError
        except ValueError:
            print("\nERROR: Invalid Choice!!")
            continue

        else:
            break

    match UserChoice:
        case 1:
            VWC_Counter()

        case 2:
            print("\nGoodbye and look forward!\n")

        case _:
            print("Invalid Choice!")


if __name__ == '__main__':
    menu()
