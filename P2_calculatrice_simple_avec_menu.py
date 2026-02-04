

def SimpleCalculator():
    print("\n"+"-"*70)
    print("\n\t===== Welcome in the Simple calculator =====\n")
    print("\n\t\t" + "*"*10 + "Enter Your operation Below" + "*"*10)

    while True:
        try:
            operation_input = input("\n\n*****\tEnter Your Operation: ")
            calcul = eval(operation_input)
        except NameError:
            print("\n\tERROR: Enter an operation like this: 2+2 !!")
            continue

        if operation_input:
            break

    print("\n\n", operation_input, "=", calcul)

    menu()


def menu():
    print("\n"+"-"*70)
    print("\n\t===== Welcome in the calculator menu =====\n")
    calculator_dict = {1: "Simple calculator", 2: "leave"}
    for i, cc in calculator_dict.items():
        print(f"{i}: {cc}\n")

    while True:
        try:
            user_calculator_choice = int(input("\nEnter your choice here: "))
            if user_calculator_choice not in calculator_dict:
                raise ValueError
        except ValueError:
            print("\n\tError: Enter a Integer !! (1 or 2)")
            continue

        if user_calculator_choice:
            break

    match user_calculator_choice:
        case 1:
            SimpleCalculator()

        case 2:
            print("\nGoodbye and look forward !!\n\n")

        case _:
            print("\n\tInvalid Choice:", user_calculator_choice)


if __name__ == '__main__':
    menu()
