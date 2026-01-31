# Menu based calculation
while True:
    print('==================================')
    print('''
    1. Addition 
    2. Subtraction
    3. Multiplication
    4. Division
    5. Power
    6. Modulus
    7. floor division
    8. Exit''')
    choice=int(input("Enter your choice: "))
    if choice==8:
        break
    else:
        op1=int(input("Enter the first operand: "))
        op2=int(input("Eneter the second operand: "))
        if choice==1:
            print(op1+op2)
        elif choice==2:
            if op1<op2:
                print("operand 1 must be greater than operand 2")
                op1=int(input("Enter operand 1"))
                print(op1-op2)
            else:
                print(op1-op2)
        elif choice==3:
            print(op1*op2)
        elif choice==4:
            if op2==0:
                print("Denominator can't be 0, please enter valid number")
                op2=int(input('Enter non-zero number'))
                print(op1/op2)
            else:
                print(op1/op2)
        elif choice==5:
            print(op1**op2)
        elif choice==6:
            if op2==0:
                print("Denominator can't be 0, please enter valid number")
                op2=int(input('Enter non-zero number'))
                print(op1%op2)
            else:
                print(op1%op2)
        elif choice==7:
            if op2==0:
                print("Denominator can't be 0, please enter valid number")
                op2=int(input('Enter non-zero number'))
                print(op1//op2)
            else:
                print(op1//op2)

        