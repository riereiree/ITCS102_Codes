#PYTHON PROGRAMMING BASICS GUIDE
print("Hello! Let's Learn the Basics of Python Programming!")

name = input("What is your name? ")
if not name.strip():
    name = "Python Programming Learner"

print(f"\nWelcome, {name.title()}! Let's learn Python together.")

start = input("Do you want to start learning Python? (yes/no): ").strip().lower()

# MAIN MENU
def print_menu(name):
    print("\n" + "*" * 45)
    print(f"HI {name.upper()}! LET'S LEARN PYTHON".center(45))
    print("*" * 45)
    print("\t1. Print Statements")
    print("\t2. Variables")
    print("\t3. Operators")
    print("\t4. Conditionals")
    print("\t5. Loops")
    print("\t6. Lists")
    print("\t7. Functions")
    print("\t8. Run My Own Python Code")
    print("\t0. Exit")



# TOPIC 1: PRINT STATEMENTS
def print_basic():
    while True:
        print("\n--- PRINT STATEMENTS ---")
        print("\t1. Basic print()")
        print("\t2. Print with Variables")
        print("\t3. F-strings and String Formatting")
        print("\t4. Escape Characters")

        choice = input("\nEnter your choice (1-4) or 'back': ").strip().lower()

        if choice == "back":
            break

        elif choice == "1":
            print("\n" + "-" * 40)
            print("BASIC PRINT()".center(40))
            print("-" * 40)

            print("\nThe print() function is used to display output.")

            print("\nINPUT")
            print('print("Hello, World!")')
            print('print("Python is fun!")')

            print("\nOUTPUT")
            print("Hello, World!")
            print("Python is fun!")

            print("\n--- YOUR TURN ---")
            message1 = input("Enter your first message: ")
            message2 = input("Enter your second message: ")

            print("\nYOUR OUTPUT")
            print(message1)
            print(message2)

        elif choice == "2":
            print("\n" + "-" * 40)
            print("PRINT WITH VARIABLES".center(40))
            print("-" * 40)

            print("\nYou can display variables using the print() function.")

            print("\nINPUT")
            print('name = "Alice"')
            print('age = 30')
            print('print("My name is", name, "and I am", age, "years old.")')

            print("\nOUTPUT")
            print("My name is Alice and I am 30 years old.")

            print("\n--- YOUR TURN ---")
            name = input("Enter your name: ")
            age = input("Enter your age: ")

            print("\nYOUR OUTPUT")
            print("My name is", name, "and I am", age, "years old.")

        elif choice == "3":
            print("\n" + "-" * 40)
            print("F-STRINGS AND STRING FORMATTING".center(40))
            print("-" * 40)

            print("\nF-strings allow you to insert variables inside strings using {}.")

            print("\nINPUT")
            print('name = "Bob"')
            print('age = 25')
            print('print(f"My name is {name} and I am {age} years old.")')

            print("\nOUTPUT")
            print("My name is Bob and I am 25 years old.")

            print("\n--- YOUR TURN ---")
            name = input("Enter your name: ")
            age = input("Enter your age: ")

            print("\nYOUR OUTPUT")
            print(f"My name is {name} and I am {age} years old.")

        elif choice == "4":
            print("\n" + "-" * 40)
            print("ESCAPE CHARACTERS".center(40))
            print("-" * 40)

            print("\nEscape characters allow you to include special characters in strings.")
            print("\nCommon escape characters:")
            print("\\n - New Line")
            print("\\t - Tab")
            print('\\" - Double Quote')
            print("\\' - Single Quote")
            print("\\\\ - Backslash")

            print("\nINPUT")
            print('print("Line 1\\nLine 2")')
            print('print("Hello\\tWorld")')

            print("\nOUTPUT")
            print("Line 1\nLine 2")
            print("Hello\tWorld")

            print("\n--- YOUR TURN ---")
            word1 = input("Enter your first word: ")
            word2 = input("Enter your second word: ")

            print("\nYOUR OUTPUT")
            print(word1 + "\n" + word2)
            print(word1 + "\t" + word2)

        else:
            print("Invalid choice. Please try again.")


# TOPIC 2: VARIABLES
def variable_basic():
    while True:
        print("\n--- VARIABLES ---")
        print("\t1. Creating Variables")
        print("\t2. Assigning Values")
        print("\t3. Variable Naming Rules")

        choice = input("\nEnter your choice (1-3) or 'back': ").strip().lower()

        if choice == "back":
            break

        elif choice == "1":
            print("\n" + "-" * 40)
            print("CREATING VARIABLES".center(40))
            print("-" * 40)

            print("\nVariables are used to store data.")

            print("\nINPUT")
            print('name = "Alice"')
            print("age = 30")
            print("print(name)")
            print("print(age)")

            print("\nOUTPUT")
            print("Alice")
            print("30")

            print("\n--- YOUR TURN ---")
            name = input("Enter your name: ")
            age = input("Enter your age: ")

            print("\nYOUR OUTPUT")
            print(name)
            print(age)

        elif choice == "2":
            print("\n" + "-" * 40)
            print("ASSIGNING VALUES".center(40))
            print("-" * 40)

            print("\nYou can assign values using the assignment operator =.")

            print("\nINPUT")
            print("x = 5")
            print("y = 10")
            print("z = x + y")
            print("print(z)")

            print("\nOUTPUT")
            print("15")

            print("\n--- YOUR TURN ---")
            x = int(input("Enter the value of x: "))
            y = int(input("Enter the value of y: "))

            z = x + y

            print("\nYOUR OUTPUT")
            print(z)

        elif choice == "3":
            print("\n" + "-" * 40)
            print("VARIABLE NAMING RULES".center(40))
            print("-" * 40)

            print("\nRules for naming variables:")
            print("- Variable names can contain letters, numbers, and underscores.")
            print("- They cannot start with a number.")
            print("- They are case-sensitive.")
            print("- Spaces are not allowed.")
            print("- Python keywords cannot be used as variable names.")

            print("\nINPUT")
            print('student_name = "Alice"')
            print("student_age = 20")

            print("\nOUTPUT")
            print("Alice")
            print("20")

        else:
            print("Invalid choice. Please try again.")


# TOPIC 3: OPERATORS
def operator_basic():
    while True:
        print("\n--- OPERATORS ---")
        print("\t1. Arithmetic Operators")
        print("\t2. Comparison Operators")
        print("\t3. Logical Operators")

        choice = input("\nEnter your choice (1-3) or 'back': ").strip().lower()

        if choice == "back":
            break

        elif choice == "1":
            print("\n" + "-" * 40)
            print("ARITHMETIC OPERATORS".center(40))
            print("-" * 40)

            print("\nArithmetic operators perform mathematical operations.")

            print("\nINPUT")
            print("a = 10")
            print("b = 5")
            print("print(a + b)  # Addition")
            print("print(a - b)  # Subtraction")
            print("print(a * b)  # Multiplication")
            print("print(a / b)  # Division")
            print("print(a % b)  # Modulus")
            print("print(a ** b) # Exponentiation")
            print("print(a // b) # Floor Division")

            print("\nOUTPUT")
            print("15")
            print("5")
            print("50")
            print("2.0")
            print("0")
            print("100000")
            print("2")

            print("\n--- YOUR TURN ---")
            a = int(input("Enter the first number: "))
            b = int(input("Enter the second number: "))

            print("\nYOUR OUTPUT")
            print("Addition:", a + b)
            print("Subtraction:", a - b)
            print("Multiplication:", a * b)

            if b != 0:
                print("Division:", a / b)
                print("Modulus:", a % b)
                print("Floor Division:", a // b)
            else:
                print("Cannot divide by zero.")

            print("Exponentiation:", a ** b)

        elif choice == "2":
            print("\n" + "-" * 40)
            print("COMPARISON OPERATORS".center(40))
            print("-" * 40)

            print("\nComparison operators are used to compare two values.")

            print("\nINPUT")
            print("x = 10")
            print("y = 20")
            print("print(x == y)  # Equal to")
            print("print(x != y)  # Not equal to")
            print("print(x > y)   # Greater than")
            print("print(x < y)   # Less than")
            print("print(x >= y)  # Greater than or equal to")
            print("print(x <= y)  # Less than or equal to")

            print("\nOUTPUT")
            print("False")
            print("True")
            print("False")
            print("True")
            print("False")
            print("True")

            print("\n--- YOUR TURN ---")
            x = int(input("Enter the first number: "))
            y = int(input("Enter the second number: "))

            print("\nYOUR OUTPUT")
            print("Equal to:", x == y)
            print("Not equal to:", x != y)
            print("Greater than:", x > y)
            print("Less than:", x < y)
            print("Greater than or equal to:", x >= y)
            print("Less than or equal to:", x <= y)

        elif choice == "3":
            print("\n" + "-" * 40)
            print("LOGICAL OPERATORS".center(40))
            print("-" * 40)

            print("\nLogical operators combine conditional statements.")

            print("\nINPUT")
            print("x = 10")
            print("print(x > 5 and x < 15)  # AND")
            print("print(x > 15 or x < 15)  # OR")
            print("print(not(x > 5))        # NOT")

            print("\nOUTPUT")
            print("True")
            print("True")
            print("False")

            print("\n--- YOUR TURN ---")
            x = int(input("Enter a number: "))

            print("\nYOUR OUTPUT")
            print("AND:", x > 5 and x < 15)
            print("OR:", x > 15 or x < 15)
            print("NOT:", not(x > 5))

        else:
            print("Invalid choice. Please try again.")


# TOPIC 4: CONDITIONALS
def conditional_basic():
    while True:
        print("\n--- CONDITIONALS ---")
        print("\t1. If Statements")
        print("\t2. If-Else Statements")
        print("\t3. Elif Statements")
        print("\t4. Nested Conditionals")

        choice = input("\nEnter your choice (1-4) or 'back': ").strip().lower()

        if choice == "back":
            break

        elif choice == "1":
            print("\n" + "-" * 40)
            print("IF STATEMENTS".center(40))
            print("-" * 40)

            print("\nIf statements execute code when a condition is true.")

            print("\nINPUT")
            print("x = 10")
            print("if x > 5:")
            print('    print("x is greater than 5")')

            print("\nOUTPUT")
            print("x is greater than 5")

            print("\n--- YOUR TURN ---")
            x = int(input("Enter a number: "))

            print("\nYOUR OUTPUT")
            if x > 5:
                print("x is greater than 5")

        elif choice == "2":
            print("\n" + "-" * 40)
            print("IF-ELSE STATEMENTS".center(40))
            print("-" * 40)

            print("\nIf-Else statements execute different blocks depending on a condition.")

            print("\nINPUT")
            print("x = 3")
            print("if x > 5:")
            print('    print("x is greater than 5")')
            print("else:")
            print('    print("x is not greater than 5")')

            print("\nOUTPUT")
            print("x is not greater than 5")

            print("\n--- YOUR TURN ---")
            x = int(input("Enter a number: "))

            print("\nYOUR OUTPUT")
            if x > 5:
                print("x is greater than 5")
            else:
                print("x is not greater than 5")

        elif choice == "3":
            print("\n" + "-" * 40)
            print("ELIF STATEMENTS".center(40))
            print("-" * 40)

            print("\nElif statements allow you to check multiple conditions.")

            print("\nINPUT")
            print("score = 85")
            print("if score >= 90:")
            print('    print("Excellent")')
            print("elif score >= 75:")
            print('    print("Passed")')
            print("else:")
            print('    print("Needs improvement")')

            print("\nOUTPUT")
            print("Passed")

            print("\n--- YOUR TURN ---")
            score = int(input("Enter your score: "))

            print("\nYOUR OUTPUT")
            if score < 0 or score > 100:
                print("Please enter a score from 0 to 100.")
            elif score >= 90:
                print("Excellent")
            elif score >= 75:
                print("Passed")
            else:
                print("Needs improvement")

        elif choice == "4":
            print("\n" + "-" * 40)
            print("NESTED CONDITIONALS".center(40))
            print("-" * 40)

            print("\nNested conditionals place one conditional statement inside another.")

            print("\nINPUT")
            print("x = 10")
            print("if x > 5:")
            print("    if x < 15:")
            print('        print("x is between 5 and 15")')
            print("    else:")
            print('        print("x is greater than or equal to 15")')
            print("else:")
            print('    print("x is less than or equal to 5")')

            print("\nOUTPUT")
            print("x is between 5 and 15")

            print("\n--- YOUR TURN ---")
            x = int(input("Enter a number: "))

            print("\nYOUR OUTPUT")
            if x > 5:
                if x < 15:
                    print("x is between 5 and 15")
                else:
                    print("x is greater than or equal to 15")
            else:
                print("x is less than or equal to 5")

        else:
            print("Invalid choice. Please try again.")


# TOPIC 5: LOOPS
def loop_basic():
    while True:
        print("\n--- LOOPS ---")
        print("\t1. For Loops")
        print("\t2. While Loops")

        choice = input("\nEnter your choice (1-2) or 'back': ").strip().lower()

        if choice == "back":
            break

        elif choice == "1":
            print("\n" + "-" * 40)
            print("FOR LOOPS".center(40))
            print("-" * 40)

            print("\nFor loops repeat code for each item in a sequence.")

            print("\nINPUT")
            print('fruits = ["apple", "banana", "cherry"]')
            print("for fruit in fruits:")
            print("    print(fruit)")

            print("\nOUTPUT")
            print("apple")
            print("banana")
            print("cherry")

            print("\n--- YOUR TURN ---")
            count = int(input("How many fruits do you want to enter? "))

            fruits = []
            for i in range(count):
                fruit = input("Enter a fruit: ")
                fruits.append(fruit)

            print("\nYOUR OUTPUT")
            for fruit in fruits:
                print(fruit)

        elif choice == "2":
            print("\n" + "-" * 40)
            print("WHILE LOOPS".center(40))
            print("-" * 40)

            print("\nWhile loops repeat code as long as a condition is true.")

            print("\nINPUT")
            print("count = 0")
            print("while count < 5:")
            print("    print(count)")
            print("    count += 1")

            print("\nOUTPUT")
            print("0")
            print("1")
            print("2")
            print("3")
            print("4")

            print("\n--- YOUR TURN ---")
            limit = int(input("Enter the number where the loop should stop: "))

            print("\nYOUR OUTPUT")
            count = 0
            while count < limit:
                print(count)
                count += 1

        else:
            print("Invalid choice. Please try again.")


# TOPIC 6: LISTS
def list_basic():
    while True:
        print("\n--- LISTS ---")
        print("\t1. Create and Access a List")
        print("\t2. Change a List Item")
        print("\t3. Add and Remove Items")
        print("\t4. List Length and Loop")

        choice = input("\nEnter your choice (1-4) or 'back': ").strip().lower()

        if choice == "back":
            break

        elif choice == "1":
            print("\n" + "-" * 40)
            print("CREATING AND ACCESSING LISTS".center(40))
            print("-" * 40)

            print("\nLists store multiple ordered items. Indexes start at 0.")

            print("\nINPUT")
            print('fruits = ["apple", "banana", "cherry"]')
            print("print(fruits[0])")
            print("print(fruits[-1])")

            print("\nOUTPUT")
            fruits = ["apple", "banana", "cherry"]
            print(fruits[0])
            print(fruits[-1])

        elif choice == "2":
            print("\n" + "-" * 40)
            print("CHANGING LIST ITEMS".center(40))
            print("-" * 40)

            print("\nYou can change an item by using its index.")

            print("\nINPUT")
            print('fruits = ["apple", "banana", "cherry"]')
            print('fruits[1] = "orange"')
            print("print(fruits)")

            print("\nOUTPUT")
            fruits = ["apple", "banana", "cherry"]
            fruits[1] = "orange"
            print(fruits)

        elif choice == "3":
            print("\n" + "-" * 40)
            print("ADDING AND REMOVING ITEMS".center(40))
            print("-" * 40)

            print("\nUse append() to add and remove() to delete an item.")

            print("\nINPUT")
            print('fruits = ["apple", "banana", "cherry"]')
            print('fruits.append("grape")')
            print('fruits.remove("banana")')
            print("print(fruits)")

            print("\nOUTPUT")
            fruits = ["apple", "banana", "cherry"]
            fruits.append("grape")
            fruits.remove("banana")
            print(fruits)

        elif choice == "4":
            print("\n" + "-" * 40)
            print("LIST LENGTH AND LOOP".center(40))
            print("-" * 40)

            print("\nThe len() function counts the number of items in a list.")

            print("\nINPUT")
            print('fruits = ["apple", "banana", "cherry"]')
            print("print(len(fruits))")
            print("for fruit in fruits:")
            print("    print(fruit)")

            print("\nOUTPUT")
            fruits = ["apple", "banana", "cherry"]
            print("Number of fruits:", len(fruits))
            for fruit in fruits:
                print(fruit)

        else:
            print("Invalid choice. Please try again.")


# TOPIC 7: FUNCTIONS
def function_basic():
    while True:
        print("\n--- FUNCTIONS ---")
        print("\t1. Built-in Functions")
        print("\t2. Create and Call a Function")
        print("\t3. Parameters and Return Values")

        choice = input("\nEnter your choice (1-3) or 'back': ").strip().lower()

        if choice == "back":
            break

        elif choice == "1":
            print("\n" + "-" * 40)
            print("BUILT-IN FUNCTIONS".center(40))
            print("-" * 40)

            print("\nPython has built-in functions that perform specific tasks.")

            print("\nINPUT")
            print("numbers = [4, 8, 2]")
            print("print(len(numbers))")
            print("print(max(numbers))")

            print("\nOUTPUT")
            numbers = [4, 8, 2]
            print(len(numbers))
            print(max(numbers))

        elif choice == "2":
            print("\n" + "-" * 40)
            print("CREATE AND CALL A FUNCTION".center(40))
            print("-" * 40)

            print("\nYou can create your own function using the def keyword.")

            print("\nINPUT")
            print("def greet():")
            print('    print("Hello!")')
            print("greet()")

            print("\nOUTPUT")
            def greet():
                print("Hello!")

            greet()

        elif choice == "3":
            print("\n" + "-" * 40)
            print("PARAMETERS AND RETURN VALUES".center(40))
            print("-" * 40)

            print("\nParameters receive values, while return sends a result back.")

            print("\nINPUT")
            print("def add(a, b):")
            print("    return a + b")
            print("print(add(3, 5))")

            print("\nOUTPUT")
            def add(a, b):
                return a + b

            print(add(3, 5))

        else:
            print("Invalid choice. Please try again.")


# RUN MY OWN PYTHON CODE
def run_own_code():
    print("\n" + "-" * 40)
    print("RUN MY OWN PYTHON CODE".center(40))
    print("-" * 40)

    print("\nEnter Python code line by line.")
    print("Type 'done' when you are finished.")

    lines = []

    while True:
        line = input("... ")

        if line.strip().lower() == "done":
            break

        lines.append(line)

    if not any(line.strip() for line in lines):
        print("No code entered.")
        return

    try:
        exec("\n".join(lines), {})
    except Exception as error:
        print(f"Code error: {error}")


# MAIN PROGRAM
if start == "yes":
    print("\nGreat! Let's get started.")

    while True:
        print_menu(name)

        choice = input("\nEnter your choice (0-8): ").strip()

        if choice == "1":
            print_basic()

        elif choice == "2":
            variable_basic()

        elif choice == "3":
            operator_basic()

        elif choice == "4":
            conditional_basic()

        elif choice == "5":
            loop_basic()

        elif choice == "6":
            list_basic()

        elif choice == "7":
            function_basic()

        elif choice == "8":
            run_own_code()

        elif choice == "0":
            print("\nThank you for learning Python with us!")
            print(f"Goodbye, {name.title()}!")
            break

        else:
            print("Invalid choice. Please enter a number from 0-8.")

else:
    print("\nNo worries! You can start learning anytime. Goodbye!")
