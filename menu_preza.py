print("Hello! Let's Learn the Basics of Python Programming!")
name = input("What is your name? ")
if not name.strip():
    name = "Learner"
print(f"\nWelcome, {name.title()}! Let's learn Python together.")

start = input("Do you want to start learning Python? (yes/no): ").strip().lower()
if start == "yes":
    print("\nGreat! Let's get started.")
else:
    print("\nNo worries! You can start learning anytime. Goodbye!")


def demo(title, explanation, code):
    print("\n" + "=" * 45)
    print(title.center(45))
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
        print("\n" + "=" * 45)
        print(title.center(45))
        for number, (name, _) in enumerate(items, start=1):
            print(f"{number}. {name}")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()
        if choice == "0":
            return
        try:
            items[int(choice) - 1][1]()
        except (ValueError, IndexError):
            print("Invalid choice. Please try again.")

#MAIN MENU

def print_menu(name):
    print("\n" + "=" * 45)
    print(f"HI {name.upper()}! LET'S LEARN PYTHON".center(45))
    print("=" * 45)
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
    print(f"\nWelcome, {name}! Let's learn Python together.")

    while True:
        print_menu(name)
        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            print(f"Thanks for learning, {name}! Goodbye.")
            break
        elif choice == "1":
            print_topic()
        elif choice == "2":
            print_variables()
        elif choice == "3":
            print_operators()
        elif choice == "4":
            print_conditionals()
        elif choice == "5":
            print_loops()
        elif choice == "6":
            print_lists()
        elif choice == "7":
            print_functions()
        elif choice == "8":
            run_own_code()
        elif choice == "0":
            print(f"Thanks for learning, {name}! Goodbye.")
            break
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

#TOPIC 3: OPERATORS

def operator_arithmetic():
    demo(
        "Arithmetic Operators",
        "Arithmetic operators are used to perform mathematical calculations such as addition '+', " \
        "subtraction '-', multiplication '*', and division '/', exponentiation '**', floor division '//', and modulus '%'.",
        'a = 15\n'
        'b = 5\n'
        'print(a + b)\n'
        'print(a - b)\n'
        'print(a * b)\n'
        'print(a / b)\n'
        'print(a ** b)\n'
        'print(a // b)\n'
        'print(a % b)',
    )


def operator_assignment():
    demo(
        "Assignment Operators",
        "Assignment operators are used to assign values to variables and update their values, " \
        "such as '=', '+=', '-=', '*=', and '/='.",
        'x = 10\n'
        'print(x)\n'
        'x += 5\n'
        'print(x)\n'
        'x -= 3\n'
        'print(x)\n'
        'x *= 2\n'
        'print(x)\n'
        'x /= 4\n'
        'print(x)',
    )


def operator_comparison():
    demo(
        "Comparison Operators",
        "Comparison operators compare two values and return either True or False.",
        'a = 10\n'
        'b = 5\n'
        'print(a == b)\n'
        'print(a != b)\n'
        'print(a > b)\n'
        'print(a < b)\n'
        'print(a >= b)\n'
        'print(a <= b)',
    )


def operator_logical():
    demo(
        "Logical Operators",
        "Logical operators combine conditional statements using and, or, and not.",
        'a = True\n'
        'b = False\n'
        'print(a and b)\n'
        'print(a or b)\n'
        'print(not a)',
    )


def print_operators():
    run_submenu("OPERATORS", [
        ("Arithmetic Operators", operator_arithmetic),
        ("Assignment Operators", operator_assignment),
        ("Comparison Operators", operator_comparison),
        ("Logical Operators", operator_logical),
    ])

#TOPIC 4: CONDITIONALS

def conditional_basic():
    demo(
        "Basic Conditionals",
        "Conditionals allow you to execute code based on certain conditions using if, elif, and else statements.",
        'age = 18\n'
        'if age >= 18:\n'
        '    print("You are an adult.")\n'
        'else:\n'
        '    print("You are not an adult.")',
    )

def conditional_nested():
    demo(
        "Nested Conditionals",
        "You can nest conditionals inside each other to check multiple conditions.",
        'age = 20\n'
        'if age >= 18:\n'
        '    print("You are an adult.")\n'
        '    if age >= 65:\n'
        '        print("You are a senior citizen.")\n'
        'else:\n'
        '    print("You are not an adult.")',
    )

def print_conditionals():
    run_submenu("CONDITIONALS", [
        ("Basic Conditionals", conditional_basic),
        ("Nested Conditionals", conditional_nested),
    ])
