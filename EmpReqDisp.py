def annual(sal):
    return 12*sal

def bonus(sal,percentage):
    return sal*(1+(percentage/100))

def employee(name,dept,sal):
    return f"{name} works in {dept} and earns in {sal}"


methods={"annual":annual,"bonus":bonus,"employee":employee}

request = {
    "method": "employee",
    "params": {
        "name": "Ranjith",
        "dept": "AI",
        "sal": 50000
    }
}

method1=request["method"]

if method1 not in methods:
    print("Enter a valid method")

else:
    try:
        result=methods[method1](**request["params"])
        print(result)
    except TypeError:
        print("Invalid parameters")

    