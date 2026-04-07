while True:
    number1 = int(input('Please select the first number: '))
    number2 = int(input('Please select the second number: '))
    operation = input("Please select an arithmetic operation: ")
    if operation == '+':
        print('Result:',number1 + number2)
    elif operation == '-':
        print('Result:',number1 - number2)
    elif operation == '*':
        print('Result:', number1 * number2)
    elif operation == '/':
        print('Result:',number1 / number2)
    else:
        print('This program can only add, subtract, divide, multiply.')
    user_exit = input('Do you want to exit this program? [y/N]: ')
    if user_exit == '' or user_exit == ' ' or user_exit == '   ' or user_exit == 'n' or user_exit == 'N' or user_exit == 'No' or user_exit == 'NO':
        continue
    elif user_exit == 'Y' or user_exit == 'y' or user_exit == 'yes' or user_exit == 'Yes' or user_exit == 'YES':
        break