def MutiplicationTable():
    print("\n", "-"*70)
    print("\t===== Welcome in the Multiplication Table =====")
    for i in range(2, 13):
        print("\n", "~"*70)
        print(f"\t===== multiplication table of {i} =====")
        for x in range(13):
            print(f"{i} * {x} = {i*x}")
    print("\n")
    menu()


def FibonacciReccurence():
    print("\n", "\u2192"*70)
    print("\t===== Welcome in the Fibonacci reccurence =====")
    fibo_list = []
    while True:
        try:
            stop_fibo = int(input("\nEnter a number the fibonacci reccurence will stop: "))
        except ValueError as e:
            print(f"\nERROR: {e}: Enter an Integer !!")
            continue
        else:
            break

    i = 1
    fibo_list.append(i)
    for x in range(1, stop_fibo + 1):
        fibo_list.append(fibo_list[x-2] + fibo_list[x-1])

    print("\n\t====== Your Fibonacci Reccurence is: ======")
    print(f"\n\t\t{fibo_list}\n")
    menu()
        


def menu():
    print("\n", "-"*70)
    print("\t===== Welcome in the Multiplication Table/Fibonacci reccurence menu choice =====")
    mult_fibo_dict = {1: "Multiplication Table", 2: "Fibonacci Recurrence", 3: "Leave"}
    for i,mf in mult_fibo_dict.items():
        print(f"{i}: {mf}")

    while True:
        try:
            user_choice = int(input("\nEnter a Figure in the list above: "))
            if user_choice not in mult_fibo_dict:
                raise ValueError
        except ValueError:
            print("\nERROR: Your choice was not in the list, retry !!")
            continue
        else:
            break

    match user_choice:

        case 1:
            MutiplicationTable()

        case 2:
            FibonacciReccurence()

        case 3:
            print("\nGoodbye have a good day !!\n\n")


if __name__ == '__main__':
    menu()
