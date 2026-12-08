def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b

methods={"add":add,"subtract":subtract,"multiply":multiply,"divide":divide}


operation=input("Enter the operation name")

if operation not in methods:
    print("Invalid method")

else:
    try:
        num1=int(input("Enter one number"))
        num2=int(input("Enter the second number"))
        result=methods[operation](num1,num2)
        print("Result:",result)

    except ZeroDivisionError:
        print("Cannot divide by 0")

    except ValueError:
        print("Enter valid numbers")

        

    
