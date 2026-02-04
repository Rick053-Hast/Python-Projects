# une année Bisextille est divisible par 4 et
# [divisible par 400 ou
# mais n'est pas divisible par 100 (si oui elle n'est pas Bisextille)]

def Number(number):
    if number % 2 == 0:
        signe = "EVEN"
    else:
        signe = "ODD"

    print(f"\nYour Number {number} is {signe}\n")


def Year(year):
    Bissextile_4 = year % 4
    NotBissextile_100 = year % 100
    Bissextile_400 = year % 200

    if Bissextile_4 == 0 and (NotBissextile_100 != 0 or Bissextile_400 == 0):
        signe = "Bissextile"
    else:
        signe = "Not Bissextile"

    print(f"The Year {year} is/was {signe}\n")


def NumberYear():
    print("\n", "-"*70)

    while True:
        try:
            user_number = int(input("Enter A Number: "))
            user_year = int(input("Enter A Year: "))
        except ValueError:
            print("\nERROR: Enter a integer\n")
            continue
        else:
            break

    Number(user_number)
    Year(user_year)
    menu


def menu():
    print("\n", "-"*70)
    print("\n===== Welcome in the Even/Odd and Bissextile Year =====")
    menu_dict = {1: "Enter a Number and Year", 2: "Leave"}
    for i, eoy in menu_dict.items():
        print(f"{i}: {eoy}")

    while True:
        try:
            user_choice = int(input("\nPut your devicion here: "))
            if user_choice not in menu_dict:
                raise ValueError
        except ValueError:
            print("\nERROR: Enter a figure in the list above !!")
            continue
        else:
            break

    match user_choice:

        case 1:
            NumberYear()

        case 2:
            print("\nGoodbye !!")


if __name__ == '__main__':
    menu()
