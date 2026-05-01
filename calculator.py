# Show the text with the title and the choices in the command line
def show_text():
    print("\n")
    print("What operation type want to do?")
    print("------------------------------------")
    print("1. Sum")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("------------------------------------")

# Validate if the operation type is valid
def validateOperationType(operation):
    match(operation):
        case 1 | 2 | 3 | 4:
            return True
        case _:
            return False

### Validate the operation, x and y variables
def validateData(operation, x, y):
    if not validateOperationType(operation):
        return "The Operation Type is invalid."
    if not isinstance(x, int):
        return "The number 1 is not an integer."
    if not isinstance(y, int):
        return "The number 2 is not an integer."
    return False

# Do the math operation
def func_operation (operation, x, y):
    match(operation):
        case 1:
            return x + y
        case 2:
            return x - y
        case 3:
            return x * y
        case 4:
            return x / y
        case _:
            return "Error during the operation"

# Function where show the text, take the variables, validate it and return the result
def calculation () :

    show_text()

    try:

        operation = int(input("Operation: "))
        x = int(input("Number 1: "))
        y = int(input("Number 2: "))

        result = validateData(operation, x, y)

        if(result):
            return result

        return func_operation(operation, x, y)
    
    except:
        return "An error has occurred. Please, try again."
    
print(f"Result: {calculation()}")