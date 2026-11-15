import json

def read_json_from_file(filepath):
    try:
        with open(filepath, "r") as file:
            device = json.load(file)
        return device
    except Exception as e:
        print("Load failed")
        return None

def write_json_to_file(filepath, device):
    try:
        with open(filepath, "w") as file:
            json.dump(device, file, indent=2)
        return False
    except Exception as e:
        print("Write failed")
        return True
 
def main():
    filepath = "device.json"
    device = read_json_from_file(filepath)
    print("Disabled interfaces: ")
    disabled_count = 0
    for interface in device["interfaces"]:
        if interface["enabled"] == False:
            print(interface["name"])
            disabled_count += 1
    print(f"Total disabled interface: {disabled_count}")

    device["location"] = "CML lab"

    new_interface = {
        "name":"Loopback10",
        "ip":"10.10.10.1",
        "enable": True
    }
    device["interfaces"].append(new_interface)

    write_json_to_file(filepath, device)
    updated_device = read_json_from_file(filepath)
    print(updated_device)
    
main()
