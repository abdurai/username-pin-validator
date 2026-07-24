import time
from validator import validate_username, validate_pin


def main():
    username = validate_username()
    pin = validate_pin()

    time.sleep(2)

    print("\nCongratulations!")
    print(f"Your username is '{username}'")
    print(f"Your PIN-Code is '{pin}'")


if __name__ == "__main__":
    main()