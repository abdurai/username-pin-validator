import time


def validate_username():
    while True:
        username = input("Enter a username: ")

        if len(username) < 6:
            notification = "Your username can't be less than 6 characters."
        elif len(username) > 12:
            notification = "Your username can't be more than 12 characters."
        elif " " in username:
            notification = "Your username must not contain spaces."
        elif not username.isalpha():
            notification = "Your username must contain only letters."
        else:
            print(f"Your username has been verified as '{username}'!")
            time.sleep(1.5)
            return username

        print(notification)
        time.sleep(1.5)


def validate_pin():
    while True:
        try:
            pin = input("Enter a PIN-Code: ")

            if not pin.isdigit():
                print("Your PIN-Code must contain only numbers.")
                continue

            if len(pin) < 4:
                notification = "Your PIN-Code can't be less than 4 digits."
            elif len(pin) > 6:
                notification = "Your PIN-Code can't be more than 6 digits."
            elif len(set(pin)) == 1:
                notification = "Your PIN-Code must not contain recurring numbers."
            else:
                print(f"Your PIN-Code has been verified as {pin}!")
                time.sleep(2)
                return pin

            print(notification)
            time.sleep(1.5)

        except ValueError:
            print("Invalid PIN-Code.")