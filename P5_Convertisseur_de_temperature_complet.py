def User_Temperature(temp):
    print("\n", "-"*70)
    while True:
        try:
            User_temp = float(input(f"\nEnter The {temp} temperature here: "))
            if User_temp == "":
                raise ValueError
        except ValueError:
            print("\nERROR: Enter a float value !!")
            continue
        else:
            break

    return User_temp


def Celsius():
    cel_temp = User_Temperature("Celsius")

    Fah_temp = ((cel_temp*9)/5) + 32

    Kel_temp = (cel_temp + 273.15)

    print("\n\t-----     The Convertion is:    -----")
    print(f"\t\t{cel_temp}°C = {Fah_temp}°F = {Kel_temp}K\n\n")
    menu()


def Fahrenheit():
    Fah_temp = User_Temperature("Fahrenheit")

    cel_temp = ((Fah_temp - 32)*5)/9

    Kel_temp = (((Fah_temp - 32)*5)/9) + 273.15

    print("\n\t-----     The Convertion is:    -----")
    print(f"\t\t{Fah_temp}°F = {cel_temp}°C = {Kel_temp}K\n\n")
    menu()


def Kelvin():
    Kel_temp = User_Temperature("Kelvin")

    Fah_temp = (((Kel_temp - 273.15)*9)/5) + 32

    cel_temp = Kel_temp - 273.15

    print("\n\t-----     The Convertion is:    -----")
    print(f"\t\t{Kel_temp}K = {Fah_temp}°F = {cel_temp}°C\n\n")
    menu()


def menu():
    print("\n", "-"*70)
    print("\n\t===== Welcome in The Temperature Converter =====")
    TempDict1 = {1: "Celsius", 2: "Fahrenheit"}
    TempDict2 = {3: "Kelvin", 4: "Leave"}

    for i, temp in TempDict1.items():
        print(f"{i}: Degree {temp}")

    for i, temp in TempDict2.items():
        print(f"{i}: Degree {temp}")

    while True:
        try:
            userChoice = int(input("\nEnter Your Choice Here: "))
            if (userChoice not in TempDict1) and (userChoice not in TempDict2):
                raise ValueError
        except ValueError:
            print("\nERROR: Your Choice not in the List Above!")
            continue
        else:
            break

    match userChoice:

        case 1:
            Celsius()

        case 2:
            Fahrenheit()

        case 3:
            Kelvin()

        case 4:
            print("\nGoodbye!!\n\n")


if __name__ == '__main__':
    menu()
