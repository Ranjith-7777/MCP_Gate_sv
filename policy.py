import json


def read_file(filename):
    return f"Reading {filename}"


def write_file(filename):
    return f"Writing {filename}"


def delete_file(filename):
    return f"Deleting {filename}"


methods = {
    "read_file": read_file,
    "write_file": write_file,
    "delete_file": delete_file
}

policies = {
    "read_file": "allow",
    "write_file": "allow",
    "delete_file": "deny"
}


def evaluate_policy(method):
    return policies.get(method, "deny")


def handle_request(request):

    method = request["method"]
    params = request["params"]
    request_id = request["id"]

    # Step 1: Validate method
    if method not in methods:
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {
                "code": -32601,
                "message": "Method not found"
            }
        }

    # Step 2: Evaluate security policy
    if evaluate_policy(method) != "allow":
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {
                "code": -32001,
                "message": "Permission denied"
            }
        }

    # Step 3: Execute the authorized function
    try:
        result = methods[method](**params)

        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": result
        }

    except TypeError:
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
    "method": "delete_file",
    "params": {
        "filename": "important.txt"
    }
}

response = handle_request(request)

print(json.dumps(response, indent=4))