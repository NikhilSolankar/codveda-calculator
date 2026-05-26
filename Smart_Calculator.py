try:
    number1=int(input("Enter 1st Number:- "))
    operator=input("Enter Operator +,-,*,/:- ")
    number2=int(input("Enter 2nd Number:- "))
    
    if operator=="+":
        Result=number1+number2
    
    elif operator=="-":
        Result=number1-number2

    elif operator=="*":
        Result=number1*number2
    
    elif operator=="/":
        Result=number1/number2

    else:
        print("Please Enter Correct Operator")
        Result=None

    if Result is not None:
        print(Result)

        with open("Calculator.txt",'a') as file:
            file.write(f"The Result is:- {Result}\n")

except ValueError:
    print("Invalid Data")

except ZeroDivisionError:
    print("Cannot Divided by 0")

finally:
    print("END OF PROGRAM")
    

