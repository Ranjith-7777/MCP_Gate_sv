def add(*args):
    print(args)
    return sum(args)

def multiply(a,b):
    return a*b

numbers = [10,20]

result=multiply(*numbers)

print(result)