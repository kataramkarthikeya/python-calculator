def add(a, b):
    return (a+b)


def subtract(a, b):
    return (a-b)


def multiply(a, b):
    return (a*b)

def divide(a, b):
    return (a/b)


operaters_dict = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
number1 = int(input("Enter the first number : "))
for symbol in operaters_dict:
    print(symbol)
while True :
    operator = input("Pick an operation : ")
    number2 = int(input("Enter the secound number : "))
    if operator not in operaters_dict:
        print("invalid")
        continue
    if operator == "/"  and number2 == 0:
        print("cannot divide by zero")
        continue
    calculater_function = operaters_dict[operator]
    output = calculater_function(number1, number2)
    print(f"{number1} {operator} {number2} = {output} ")

    user = input(f"Enter 'y' to continue calculation with {output} or n to exit :").lower()
    if user == 'y':
        number1 = output
    else :
        print("Bye")
