# Interactive Menu Final Project (with Practice Inputs)
import os


# ---------- Helper functions ----------

def clear():
    # "cls" for Windows, "clear" for Mac/Linux
    os.system("cls" if os.name == "nt" else "clear")


def header(title):
    clear()
    print("|||" + title + "|||")
    print("------------------------------")


def practice():
    print("\n>>> TRY IT YOURSELF! <<<")


def get_number(prompt):
    # Keeps asking until the user types a whole number
    while True:
        value = input(prompt)
        if value.isdigit():
            return int(value)
        print("Please enter a whole number (0 or higher) only.")


# ---------- Menus ----------

def main_menu(name):
    while True:
        clear()
        print("=====================================")
        print("INTERACTIVE MENU FINAL PROJECT")
        print("Explorer:", name)
        print("=====================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditional Statement")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Exit")
        print("=====================================")

        option = input("Enter your selected option (1-8): ")

        if option == "1":
            print_statements_program()
        elif option == "2":
            variables_program()
        elif option == "3":
            operators_program()
        elif option == "4":
            conditionals_program()
        elif option == "5":
            loops_program()
        elif option == "6":
            lists_program()
        elif option == "7":
            functions_program()
        elif option == "8":
            print("\nThank you for learning Python,", name + "!")
            print("Keep practicing!")
            break
        else:
            print("PLEASE CHOOSE FROM 1-8 ONLY!!")
            input("\nPress Enter to return to selection...")


def print_statements_menu():
    print("\n=======PRINT STATEMENTS MENU========")
    print("1. Printing Statements")
    print("2. Printing Multiple Lines")
    print("3. Printing With Variables")
    print("4. Back To Main Menu")
    print()


def variables_menu():
    print("\n=======VARIABLES MENU========")
    print("1. String Variable")
    print("2. Integer Variable")
    print("3. Multiple Variables")
    print("4. Back To Main Menu")
    print()


def operators_menu():
    print("\n=======OPERATORS MENU========")
    print("1. Arithmetic Operators")
    print("2. Comparison Operators")
    print("3. Logical Operators")
    print("4. Back To Main Menu")
    print()


def conditionals_menu():
    print("\n=======CONDITIONALS MENU========")
    print("1. If Statement")
    print("2. If-Else Statement")
    print("3. Elif Statement")
    print("4. Back To Main Menu")
    print()


def loops_menu():
    print("\n=======LOOPS MENU========")
    print("1. For Loop")
    print("2. While Loop")
    print("3. Break Statement")
    print("4. Continue Statement")
    print("5. Back To Main Menu")
    print()


def lists_menu():
    print("\n=======LISTS MENU========")
    print("1. Creating Lists")
    print("2. Accessing List Elements")
    print("3. Modifying Lists")
    print("4. Back To Main Menu")
    print()


def functions_menu():
    print("\n=======FUNCTIONS MENU========")
    print("1. Defining Functions")
    print("2. Calling Functions")
    print("3. Function Parameters")
    print("4. Back To Main Menu")
    print()


# ---------- Programs for each topic ----------

# 1. Print statements
def print_statements_program():
    while True:
        clear()
        print_statements_menu()
        option = input("Enter your selected option (1-4): ")
        clear()

        if option == "1":
            header("Print Statement")
            print("Type print(), then put your \nmessage inside the quotes.")
            print("\nExample:")
            print('\nprint("Hello, World!")')
            print("\nOutput: \nHello, World!")

            practice()
            message = input("Type any message you want to print: ")
            print("\nYour code:")
            print('print("' + message + '")')
            print("\nOutput:")
            print(message)

        elif option == "2":
            header("Print Multiple Lines")
            print("Use \\n to start a new line, or put \nyour lines inside three quotes.")
            print("\nExample:")
            print('\nprint("""Roses are red,')
            print("The sky is blue,")
            print('I am learning Python""")')
            print("\nOutput: \nRoses are red, \nThe sky is blue, \nI am learning Python")

            practice()
            line1 = input("Type line 1: ")
            line2 = input("Type line 2: ")
            line3 = input("Type line 3: ")
            print("\nOutput:")
            print(line1 + "\n" + line2 + "\n" + line3)

        elif option == "3":
            header("Print with Variables")
            print("A variable is like a box that \nstores a value.")
            print("\nExample:")
            print('\nname = "Roberto"')
            print('print("Hello,", name)')
            print("\nOutput: \nHello, Roberto")

            practice()
            my_name = input("Enter your name: ")
            my_food = input("Enter your favorite food: ")
            print("\nYour code:")
            print('print("My name is", my_name, "and I like", my_food)')
            print("\nOutput:")
            print("My name is", my_name, "and I like", my_food)

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to return to selection...")


# 2. Variables
def variables_program():
    while True:
        clear()
        variables_menu()
        option = input("Enter your selected option (1-4): ")
        clear()

        if option == "1":
            header("String Variable")
            print("A string is text. Put it \ninside quotes.")
            print("\nExample:")
            print('\nname = "Davez"')
            print("print(name)")
            print("\nOutput: \nDavez")

            practice()
            color = input("What is your favorite color? ")
            print("\nYour code:")
            print('color = "' + color + '"')
            print("print(color)")
            print("\nOutput:")
            print(color)

        elif option == "2":
            header("Integer Variable")
            print("An integer is a whole number. \nNo quotes needed.")
            print("\nExample:")
            print("\nage = 18")
            print("print(age)")
            print("\nOutput: \n18")

            practice()
            age = get_number("Enter your age: ")
            print("\nYour code:")
            print("age =", age)
            print("print(age + 1)")
            print("\nOutput (your age next year):")
            print(age + 1)

        elif option == "3":
            header("Multiple Variables")
            print("You can make many variables \nand print them together.")
            print("\nExample:")
            print('\nname = "Davez"')
            print("age = 18")
            print("print(name, age)")
            print("\nOutput: \nDavez 18")

            practice()
            name = input("Enter your name: ")
            age = get_number("Enter your age: ")
            city = input("Enter your city: ")
            print("\nYour code:")
            print("print(name, age, city)")
            print("\nOutput:")
            print(name, age, city)

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to return to selection...")


# 3. Operators
def operators_program():
    while True:
        clear()
        operators_menu()
        option = input("Enter your selected option (1-4): ")
        clear()

        if option == "1":
            header("Arithmetic Operators")
            print("They are used to do math. \n+ = add, - = subtract, \n* = multiply, / = divide")
            print("\nExample:")
            print("\na = 10")
            print("b = 5")
            print("print(a + b)")
            print("print(a - b)")
            print("print(a * b)")
            print("print(a / b)")
            print("\nOutput:\n\n15\n5\n50\n2.0")

            practice()
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("\nOutput:")
            print(a, "+", b, "=", a + b)
            print(a, "-", b, "=", a - b)
            print(a, "*", b, "=", a * b)
            if b == 0:
                print("Cannot divide by zero!")
            else:
                print(a, "/", b, "=", a / b)

        elif option == "2":
            header("Comparison Operators")
            print("They compare two values. \nThe answer is True or False.")
            print("== equal, != not equal, \n> greater than, < less than")
            print("\nExample:")
            print("\na = 10")
            print("b = 5")
            print("print(a == b)")
            print("print(a != b)")
            print("print(a > b)")
            print("print(a < b)")
            print("\nOutput:\n\nFalse\nTrue\nTrue\nFalse")

            practice()
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("\nOutput:")
            print(a, "==", b, ":", a == b)
            print(a, "!=", b, ":", a != b)
            print(a, ">", b, ":", a > b)
            print(a, "<", b, ":", a < b)

        elif option == "3":
            header("Logical Operators")
            print("They combine True and False.")
            print("and = both must be True")
            print("or = at least one is True")
            print("not = gives the opposite")
            print("\nExample:")
            print("\na = True")
            print("b = False")
            print("print(a and b)")
            print("print(a or b)")
            print("print(not a)")
            print("\nOutput:\n\nFalse\nTrue\nFalse")

            practice()
            age = get_number("Enter your age: ")
            has_id = input("Do you have an ID? (yes/no): ").lower()
            is_adult = age >= 18
            has_card = has_id == "yes"
            print("\nis_adult (age >= 18):", is_adult)
            print("has_card (answered yes):", has_card)
            print("\nOutput:")
            print("is_adult and has_card:", is_adult and has_card)
            print("is_adult or has_card:", is_adult or has_card)
            print("not is_adult:", not is_adult)

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to return to selection...")


# 4. Conditional Statement
def conditionals_program():
    while True:
        clear()
        conditionals_menu()
        option = input("Enter your selected option (1-4): ")
        clear()

        if option == "1":
            header("If Statement")
            print("It runs the code only if \nthe condition is True.")
            print("\nExample:")
            print("\nage = 18")
            print("if age >= 18:")
            print('    print("You are an adult")')
            print("\nOutput:\n\nYou are an adult")

            practice()
            age = get_number("Enter your age: ")
            print("\nOutput:")
            if age >= 18:
                print("You are an adult")
            print("(If you are below 18, nothing is printed by the if.)")

        elif option == "2":
            header("If-Else Statement")
            print("If the condition is False, \nthe else part runs.")
            print("\nExample:")
            print("\nage = 15")
            print("if age >= 18:")
            print('    print("You are an adult")')
            print("else:")
            print('    print("You are a minor")')
            print("\nOutput:\n\nYou are a minor")

            practice()
            print("The secret password is: python")
            password = input("Enter the password: ")
            print("\nOutput:")
            if password == "python":
                print("Correct! Access granted.")
            else:
                print("Wrong password. Access denied.")

        elif option == "3":
            header("Elif Statement")
            print("Use elif to check \nanother condition.")
            print("\nExample:")
            print("\ngrade = 85")
            print("if grade >= 90:")
            print('    print("Excellent")')
            print("elif grade >= 75:")
            print('    print("Passed")')
            print("else:")
            print('    print("Failed")')
            print("\nOutput:\n\nPassed")

            practice()
            grade = get_number("Enter your grade (0-100): ")
            print("\nOutput:")
            if grade >= 90:
                print("Excellent")
            elif grade >= 75:
                print("Passed")
            else:
                print("Failed")

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to return to selection...")


# 5. Loops
def loops_program():
    while True:
        clear()
        loops_menu()
        option = input("Enter your selected option (1-5): ")
        clear()

        if option == "1":
            header("For Loop")
            print("It repeats code a set \nnumber of times.")
            print("\nExample:")
            print("\nfor i in range(1, 6):")
            print("    print(i)")
            print("\nOutput:\n\n1\n2\n3\n4\n5")

            practice()
            n = get_number("Count from 1 up to what number? (max 20): ")
            if n > 20:
                n = 20
                print("Too big! Using 20 instead.")
            print("\nOutput:")
            for i in range(1, n + 1):
                print(i)

        elif option == "2":
            header("While Loop")
            print("It repeats code while the \ncondition is True.")
            print("\nExample:")
            print("\ncount = 1")
            print("while count <= 3:")
            print('    print("Hello")')
            print("    count = count + 1")
            print("\nOutput:\n\nHello\nHello\nHello")

            practice()
            count = get_number("Countdown from what number? (max 20): ")
            if count > 20:
                count = 20
                print("Too big! Using 20 instead.")
            print("\nOutput:")
            while count > 0:
                print(count)
                count = count - 1
            print("Liftoff!")

        elif option == "3":
            header("Break Statement")
            print("break stops the loop.")
            print("\nExample:")
            print("\nfor i in range(1, 6):")
            print("    if i == 3:")
            print("        break")
            print("    print(i)")
            print("\nOutput:\n\n1\n2")

            practice()
            print("Type anything and I will repeat it.")
            print("Type 'stop' to break the loop.\n")
            while True:
                word = input("Type something: ")
                if word == "stop":
                    print("Loop stopped by break!")
                    break
                print("You typed:", word)

        elif option == "4":
            header("Continue Statement")
            print("continue skips the current \nturn and goes to the next one.")
            print("\nExample:")
            print("\nfor i in range(1, 6):")
            print("    if i == 3:")
            print("        continue")
            print("    print(i)")
            print("\nOutput:\n\n1\n2\n4\n5")

            practice()
            n = get_number("Count up to what number? (max 20): ")
            if n > 20:
                n = 20
                print("Too big! Using 20 instead.")
            print("\nOutput (even numbers are skipped):")
            for i in range(1, n + 1):
                if i % 2 == 0:
                    continue
                print(i)

        elif option == "5":
            break

        else:
            print("PLEASE CHOOSE FROM 1-5 ONLY!!")

        input("\nPress Enter to return to selectionn...")


# 6. Lists
def lists_program():
    while True:
        clear()
        lists_menu()
        option = input("Enter your selected option (1-4): ")
        clear()

        if option == "1":
            header("Creating Lists")
            print("A list stores many values. \nUse square brackets [ ].")
            print("\nExample:")
            print('\nfruits = ["apple", "banana", "mango"]')
            print("print(fruits)")
            print("\nOutput:\n\n['apple', 'banana', 'mango']")

            practice()
            fruit1 = input("Enter fruit 1: ")
            fruit2 = input("Enter fruit 2: ")
            fruit3 = input("Enter fruit 3: ")
            fruits = [fruit1, fruit2, fruit3]
            print("\nYour code:")
            print("fruits = [fruit1, fruit2, fruit3]")
            print("print(fruits)")
            print("\nOutput:")
            print(fruits)

        elif option == "2":
            header("Accessing Lists")
            print("Use the position number. \nCounting starts at 0.")
            print("\nExample:")
            print('\nfruits = ["apple", "banana", "mango"]')
            print("print(fruits[0])")
            print("print(fruits[2])")
            print("\nOutput:\n\napple\nmango")

            practice()
            fruit1 = input("Enter fruit 1: ")
            fruit2 = input("Enter fruit 2: ")
            fruit3 = input("Enter fruit 3: ")
            fruits = [fruit1, fruit2, fruit3]
            print("\nYour list:", fruits)
            while True:
                position = get_number("Choose a position (0, 1, or 2): ")
                if position <= 2:
                    print("\nOutput:")
                    print("fruits[" + str(position) + "] =", fruits[position])
                    break
                print("Only 0, 1, or 2 please!")

        elif option == "3":
            header("Modifying Lists")
            print("You can change an item, \nadd one, or remove one.")
            print("\nExample:")
            print('\nfruits = ["apple", "banana", "mango"]')
            print('fruits[1] = "grapes"')
            print('fruits.append("orange")')
            print('fruits.remove("apple")')
            print("print(fruits)")
            print("\nOutput:\n\n['grapes', 'mango', 'orange']")

            practice()
            fruit1 = input("Enter fruit 1: ")
            fruit2 = input("Enter fruit 2: ")
            fruit3 = input("Enter fruit 3: ")
            fruits = [fruit1, fruit2, fruit3]
            print("\nStart:", fruits)

            new_fruit = input("\nAdd a new fruit: ")
            fruits.append(new_fruit)
            print("After append:", fruits)

            change = input("\nType a new fruit to replace the first item: ")
            fruits[0] = change
            print("After changing item 0:", fruits)

            remove = input("\nWhich fruit do you want to remove? ")
            if remove in fruits:
                fruits.remove(remove)
                print("After remove:", fruits)
            else:
                print(remove, "is not in the list.")

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to return to selection...")


# 7. Functions
def functions_program():
    while True:
        clear()
        functions_menu()
        option = input("Enter your selected option (1-4): ")
        clear()

        if option == "1":
            header("Defining Functions")
            print("A function is a block of code \nwith a name. Use def to make one.")
            print("\nExample:")
            print("\ndef greet():")
            print('    print("Hello!")')
            print("\nOutput:\n\n(nothing yet, it is not called)")

            practice()
            message = input("Type a message for your function to show: ")

            def show_message():
                print(message)

            print("\nYour function show_message() is now defined.")
            print("Notice: nothing was printed yet!")
            input("\nPress Enter to call the function...")
            print("\nOutput:")
            show_message()

        elif option == "2":
            header("Calling Functions")
            print("Type the function name with () \nto run it.")
            print("\nExample:")
            print("\ndef greet():")
            print('    print("Hello!")')
            print("\ngreet()")
            print("\nOutput:\n\nHello!")

            practice()

            def say_hello():
                print("Hello from the function!")

            times = get_number("How many times do you want to call it? (max 10): ")
            if times > 10:
                times = 10
                print("Too many! Using 10 instead.")
            print("\nOutput:")
            for i in range(times):
                say_hello()

        elif option == "3":
            header("Function Parameters")
            print("A parameter lets you send \na value into a function.")
            print("\nExample:")
            print("\ndef greet(name):")
            print('    print("Hello,", name)')
            print('\ngreet("Davez")')
            print("\nOutput:\n\nHello, Davez")

            practice()

            def greet(name):
                print("Hello,", name)

            def add(a, b):
                print(a, "+", b, "=", a + b)

            friend = input("Enter a name to greet: ")
            print("\nOutput of greet(friend):")
            greet(friend)

            print("\nNow a function with two parameters:")
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")
            print("\nOutput of add(num1, num2):")
            add(num1, num2)

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to return to selection...")


# ---------- Start of the program ---------
def start():
    clear()
    print("=====================================")
    print("   WELCOME TO PYTHON FUNDAMENTALS")
    print("=====================================")

    name = ""
    while name == "":
        name = input("\nWhat is your name? ").strip()
        if name == "":
            print("Please type your name.")

    print("\nHello,", name + "!")

    while True:
        answer = input("Do you want to learn Python fundamentals? (yes/no): ").lower().strip()
        if answer == "yes":
            print("\nGreat! Let's start,", name + "!")
            input("\nPress Enter to continue...")
            main_menu(name)
            break
        elif answer == "no":
            print("\nOkay,", name + ". Come back anytime you want to learn!")
            break
        else:
            print("Please type yes or no only.")


start()
