import os


def _get_number(prompt):
    while True:
        try:
            num = int(input(prompt))
            return num
        except ValueError:
            print("Error: Invalid input. Please enter a valid number.")


def get_option(prompt, options):
    try:
        for num, option in enumerate(options, 1):
            print(f"{num}: {option}")
        num_options = len(options)
        choice = _get_number(prompt)
        if choice <= num_options:
            return options[choice - 1]
    except ValueError:
        print("Error: Invalid input. Please enter a valid number.")


def clear_terminal():
    # For Windows
    if os.name == "nt":
        _ = os.system("cls")
    # For Mac and Linux (posix)
    else:
        _ = os.system("clear")
