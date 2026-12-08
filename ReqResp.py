import json
def add(a,b):
    return a+b

def multiply(a,b):
    return a*b

methods={"add":add,"multiply":multiply}

def handle_request(request):
    request_id=request["id"]
    method=request["method"]
    if method not in methods:
        return {    "jsonrpc": "2.0",
            "id": request_id,
            "error": {
                "code": -32601,
                "message": "Method not found"
            }
        }
    params=request["params"]
    try:
        result=methods[method](**params)
        return {"jsonrpc":"2.0","id":request_id,"result":result}


    except TypeError:
        print("Enter valid")
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {
                "code": -32602,
                "message": "Invalid parameters"
            }
        }


request = {
    "jsonrpc": "2.0",
    "id": 101,
    "method": "multiply",
    "params": {
        "a": 10,
        "b": 20
    }
}

response=handle_request(request)
output = json.dumps(response, indent=4)
print(output)