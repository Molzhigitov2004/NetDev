import json

def verify_json(filepath):
    try:
        with open(filepath, "r") as file:
            json.load(file)
        print("Verification success")
        return True
    except Exceptions as e:
        print("Verification failed")
        return False

verify_json("device.json")
        
