def bonus(sal):
    return sal+0.10*sal

def deduct(sal):
    return sal-0.05*sal

def annual(sal):
    return sal*12

def tax(sal):
    return sal-0.20*sal

operations={"bonus":bonus,"deduct":deduct,"annual":annual,"tax":tax}

operation=input("Enter the operation you want")

if operation not in operations:
    print("Enter a valid operation")

else:
    try:
        sal=float(input("Enter your salary"))
        output=operations[operation](sal)
        if sal<0:
            print("Salary cannot be negative")

    except ZeroDivisionError:
        print("Enter valid sal")

