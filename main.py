# checking the correctness of the username and password

# USERNAME:
# 1. username must contain minimum from 6 characters to 12 characters
# 2. username must contain only alphabets
# 3. username must not contain spaces

# PIN-CODE: 
# 1. PIN-Code must contain only numbers
# 2. PIN-Code must contain minimum from 4 to 6 numbers
# 3. PIN-Code must not contain recurring numbers (like 1111, 999999 etc.)


import time



def validate_username_and_pincode():
    while True:
        username = input("Enter a username: ")
        if len(username) < 6:
            notification = "Your username can't be less than 6"
        elif len(username) > 12:
            notification = "Your username can't be more than 12"
        elif username.find(" ") != -1:
            notification = "Your username must not contain with spaces"
        elif not username.isalpha():
            notification = "Your username must not contain with numbers"
        else:
            notification = f"Your username has verified as {username}!"
            time.sleep(1.5)
            print(notification)
            break

        time.sleep(1.5)

        print(notification)


    while True:
        try:
            pincode = int(input("Enter a PIN-Code: "))
            if len(str(pincode)) < 4:
                notification = "Your PIN-Code can't be less than 4."
            elif len(str(pincode)) > 6:
                notification = "Your PIN-Code can't be more than 6."
            elif int(str(pincode)[::-1]) == pincode:
                notification = "Your PIN-Code must not contain a recurring numbers."
            else:
                notification = f"Your PIN-Code has verified as {pincode}!"
                time.sleep(2)
                print(notification)
                break
    
            time.sleep(1.5)
    
            print(notification)
        except ValueError:
            print(f"Your PIN-Code must contain only numbers.")


    time.sleep(3)

    print(f"\nCongratulations!\nYour username is '{username}'\nYour PIN-Code is '{pincode}'\n")


validate_username_and_pincode()
