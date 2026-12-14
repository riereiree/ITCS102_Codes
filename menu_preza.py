def ask_name():
    name = input("What is your name? ").strip()
    if name == "":
        name = "Learner"
    return name.title()

def print_header(title):
    print("\n" + "=" * 45)
    print(title.center(45))
    print("=" * 45)

def get_choice(max_option):
    while True:
        raw = input("\nEnter your choice: ").strip()
        if raw.isdigit() and 0 <= int(raw) <= max_option:
            return int(raw)
        print(f"Invalid input. Please enter a number from 0 to {max_option}.")

def demo(title, explanation, code):
    print_header(title)
    print(explanation)
    print("\n--- Code ---")
    print(code.strip())
    print("\n--- Output ---")
    try:
        exec(code, {})
    except Exception as error:
        print(f"Error: {error}")
    input("\nPress Enter to go back...")

def run_submenu(title, items):
    while True:
        print_header(title)
        for number, (name, _) in enumerate(items, start=1):
            print(f"{number}. {name}")
        print("0. Back to Main Menu")

        choice = get_choice(len(items))
        if choice == 0:
            return
        items[choice - 1][1]()

# MAIN MENU

def print_menu(name):
    print_header(f"HI {name.upper()}! LET'S LEARN PYTHON")
    print("1. Print Statements")
    print("2. Variables")
    print("3. Operators")
    print("4. Conditionals")
    print("5. Loops")
    print("6. Lists")
    print("7. Functions")
    print("8. Run My Own Python Code")
    print("0. Exit")

def main():
    name = ask_name()
    print(f"\nWelcome, {name}! Let's learn Python together.")

    while True:
        print_menu(name)
        choice = get_choice(8)

        if choice == 0:
            print(f"Thanks for learning, {name}! Goodbye.")
            break
        elif choice == 1:
            print_topic()
        elif choice == 2:
            print_variables()
        elif choice == 3:
            print_operators()
        elif choice == 4:
            print_conditionals()
        elif choice == 5:
            print_loops()
        elif choice == 6:
            print_lists()
        elif choice == 7:
            print_functions()
        else:
            print("This topic is coming soon...")


#TOPIC 1: PRINT STATEMENTS

def print_basic():
    demo(
        "Basic print()",
        "print() displays text on the screen. Text goes inside quotes.",
        'print("Hello, World!")\n' \
        'print("Python is fun!")',
    )

def print_fstring():
    demo(
        "f-strings and escape characters",
        "f-strings put variables inside text. \\n makes a new line, \\t makes a tab. "
        "\\\" puts double quotes inside text.",
        'name = "Juan"\n'
        'age = 20\n'
        'print(f"My name is {name} and I am {age}.")\n'
        'print("Line 1\\nLine 2\\tTabbed")\n'
        'print("She said, \\"Hello\\"")',
    )

def print_topic():
    run_submenu("PRINT STATEMENTS", [
        ("Basic print()", print_basic),
        ("f-strings and escape characters", print_fstring),
    ])

#TOPIC 2: VARIABLES

def variable_basic():
    demo(
        "Basic Variables",
        "Variables store data. You can assign a value to a variable using the = operator.",
        'name = "Alice"\n'
        'age = 25\n'
        'print(name)\n'
        'print(age)',
    )

def variable_types():
    demo(
        "Variable Types",
        "Variables can hold different types of data, such as strings, integers, and floats.",
        'name = "Bob"\n'
        'age = 30\n'
        'height = 5.9\n'
        'print(type(name))\n'
        'print(type(age))\n'
        'print(type(height))',
    )

def print_variables():
    run_submenu("VARIABLES", [
        ("Basic Variables", variable_basic),
        ("Variable Types", variable_types),
    ])
