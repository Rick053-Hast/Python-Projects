from datetime import datetime

# P1: First python projects


def greet_user(name):
    date_time = datetime.now()
    hours = date_time.hour
    today_date = date_time.date()

    if 5 <= hours < 12:
        greeting = "Good Morning"

    elif 12 <= hours < 18:
        greeting = "Good Afternoon"

    elif 18 <= hours < 23:
        greeting = "Good Evening"

    else:
        greeting = "Good Night"

    display_message(greeting, name, today_date)


def display_message(greeting, name, today_date):
    print(f"\n\t\t ***** Today is {today_date} *****")
    print(f"\n\t {greeting} {name} Welcome in my First Python project\n")


def get_user_name():
    tentative = 0
    while True:
        try:
            user_name = input("Enter your user name: ").capitalize().strip()
            if user_name == "":
                raise Exception
        except Exception as e:
            print(f"ERROR({e}): Enter any name bro !!")
            continue
        
        if user_name:
            greet_user(user_name)
            break

        else:
            tentative += 1
            print("\n\t\t **** Error: Enter a Name !!! ****\n")
            if tentative == 5:
                print("\n\t--- You make", tentative, "tentative Retry ---\n\n")
                break


if __name__ == '__main__':
    get_user_name()
