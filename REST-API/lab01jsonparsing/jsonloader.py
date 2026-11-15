import json

def read_json_from_file(filepath):
    try:
        with open(filepath, "r") as file:
            device = json.load(file)
        return device
    except Exception as e:
        print("Load failed")
        return None
        
def main():
    filepath = "device.json"
    device = read_json_from_file(filepath)
    print(device["hostname"])
    print(f"interfaces count {len(device["interfaces"])}")
    for interface in device["interfaces"]:
        print(interface["name"])
        print(interface["ip"])
        print(f"enabled: {interface["enabled"]}")
main()
