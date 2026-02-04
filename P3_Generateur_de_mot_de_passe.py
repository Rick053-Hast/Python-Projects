from random import randint, choice
from string import ascii_letters, digits, punctuation


def WeakPassword():
    print("\n", "-"*70)
    weak_list = []
    max_password = 12
    min_password = 6
    rand_pass = randint(min_password, max_password)

    for i in range(rand_pass):
        Weak_choice = choice(ascii_letters)
        weak_list.append(Weak_choice)

    printable_weak_list = "".join(weak_list)
    print("\n\t\t***** Your Weak Password is *****")
    print("\n\t\t\t", printable_weak_list, "\n\n")

    password_menu()


def MediumPassword():
    print("\n", "-"*70)

    medium_list = []
    max_password = 20
    min_password = 16
    rand_pass = randint(min_password, max_password)
    all_char = ascii_letters, digits

    for i in range(rand_pass):
        choose_char = choice(all_char)
        medium_choice = choice(choose_char)
        medium_list.append(medium_choice)

    printable_medium_list = "".join(medium_list)
    print("\n\t\t***** Your Medium Password is *****")
    print("\n\t\t\t", printable_medium_list, "\n\n")

    password_menu()


def StrongPassword():
    print("\n", "-"*70)

    Strong_list = []
    max_password = 30
    min_password = 20
    rand_pass = randint(min_password, max_password)
    all_char = ascii_letters, digits, punctuation

    for i in range(rand_pass):
        choose_char = choice(all_char)
        Strong_choice = choice(choose_char)
        Strong_list.append(Strong_choice)

    printable_Strong_list = "".join(Strong_list)
    print("\n\t\t***** Your Strong Password is *****")
    print("\n\t\t\t", printable_Strong_list, "\n\n\n")

    password_menu()


def password_menu():
    print("\n", "-"*70)
    print("\n\t===== Welcome in the Password Generator menu =====")
    pg_dict1 = {1: "Weak Password", 2: "Medium Password"}
    pg_dict2 = {3: "Strong Password", 4: "Leave"}
    for i, pg in pg_dict1.items():
        print(f"{i}: {pg}\n")

    for i, pg in pg_dict2.items():
        print(f"{i}: {pg}\n")

    while True:
        try:
            print("\nChoose a Figure Above! ")
            user_Choice = int(input("\nYour decisions?: "))
            if (user_Choice not in pg_dict1) and (user_Choice not in pg_dict2):
                raise ValueError

        except ValueError:
            print("ERROR: Invalid Figure! ")
            continue

        if user_Choice:
            break

    match user_Choice:
        case 1:
            WeakPassword()

        case 2:
            MediumPassword()

        case 3:
            StrongPassword()

        case 4:
            print("\nGoodBye and lookforward !!!\n\n")


if __name__ == '__main__':
    password_menu()
