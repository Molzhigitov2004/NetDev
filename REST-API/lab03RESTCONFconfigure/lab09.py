import requests, json, urllib3

urllib3.disable_warnings()

HOST = "192.168.197.150"
BASE = f"https://{HOST}/restconf/data"
HEADERS = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}
AUTH = ("admin", "cisco")
JSONDIR = "loopbacks.json"

def parse_json_file(directory):
    try:
        with open(directory, "r", encoding='utf-8') as file:
            data = json.load(file)
            return data
    except Exception as exception:
        print(f"Could not open the file {directory}, error: {exception}")
        return None

def post_loopbacks(interface):
    interface_json = json.dumps(interface)
    url = BASE + "/ietf-interfaces:interfaces/"
    try:
        response = requests.post(
            url,
            headers=HEADERS,
            auth=AUTH,
            data=interface_json,
            verify=False
        )
        print(f"STATUS: {response.status_code}")
        response.raise_for_status()
    except requests.exceptions.HTTPError as error:
        print(f"HTTP ERROR: {error}")
    except Exception as exception:
        print(f"SOMETHING WENT WRONG: {exception}")

def get_interfaces(url):
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            auth=AUTH,
            verify=False
        )
        print(f"STATUS: {response.status_code}")
        response.raise_for_status()
        interfaces = json.loads(response.text)
        return interfaces
        
    except requests.exceptions.HTTPError as error:
        print(f"HTTP ERROR: {error}")
    except Exception as exception:
        print(f"SOMETHING WENT WRONG: {exception}")

def patch_interfaces(url, updated_data):
    updated_data = json.dumps(updated_data)
    try:
        response = requests.patch(
            url,
            headers=HEADERS,
            auth=AUTH,
            data=updated_data,
            verify=False
        )
        print(f"STATUS: {response.status_code}")
        response.raise_for_status()
    except requests.exceptions.HTTPError as error:
        print(f"HTTP ERROR: {error}")
    except Exception as exception:
        print(f"SOMETHING WENT WRONG: {exception}")

def put_interfaces(url, updated_data):
    updated_data = json.dumps(updated_data)
    try:
        response = requests.put(
            url,
            headers=HEADERS,
            auth=AUTH,
            data=updated_data,
            verify=False
        )
        print(f"STATUS: {response.status_code}")
        response.raise_for_status()
    except requests.exceptions.HTTPError as error:
        print(f"HTTP ERROR: {error}")
    except Exception as exception:
        print(f"SOMETHING WENT WRONG: {exception}")


def build_status_by_name(status_interfaces):
    status_by_name = {}
    for status in status_interfaces:
        name = status["name"]
        status_by_name[name] = status
    return status_by_name

def delete_interface(url):
    try:
        response = requests.delete(
            url,
            headers=HEADERS,
            auth=AUTH,
            verify=False
        )
        print(f"STATUS: {response.status_code}")
        response.raise_for_status()
    except requests.exceptions.HTTPError as error:
        print(f"HTTP ERROR: {error}")
    except Exception as exception:
        print(f"SOMETHING WENT WRONG: {exception}")


def main():
    # interfaces_list = parse_json_file(JSONDIR)["loopbacks"]
    # for interface in interfaces_list:
    #     post_loopbacks(interface)

    url = BASE + "/ietf-interfaces:interfaces/"
    interfaces = get_interfaces(url)["ietf-interfaces:interfaces"]["interface"]

    url = BASE + "/ietf-interfaces:interfaces-state/"
    status_interfaces = get_interfaces(url)["ietf-interfaces:interfaces-state"]["interface"]

    status_by_name = build_status_by_name(status_interfaces)

    for interface in interfaces:
        name = interface["name"]
        enabled = interface["enabled"]
        addresses = interface.get("ietf-ip:ipv4", {}).get("address")
        addr = addresses[0]["ip"] if addresses else "-"
        mask = addresses[0]["netmask"] if addresses else "-"
        print(f"INTERFACE: {name}, ADDRESS: {addr}, MASK: {mask}, ENABLED?: {enabled}")

        stats = status_by_name.get(name, {}).get("statistics", {})
        print(f"INPUT_PACKETS: {stats.get('in-unicast-pkts', '-')}, OUTPUT_PACKETS: {stats.get('out-unicast-pkts', '-')}")
        print()

    data = {
        "ietf-interfaces:interface": {
            "description": "sussy"
        }
    }
    url = BASE + "/ietf-interfaces:interfaces/interface=Loopback11"
    patch_interfaces(url, data)

    put_body = {
        "ietf-interfaces:interface": {
            "name": "Loopback11",
            "description": "updated with PUT",
            "type": "iana-if-type:softwareLoopback",
            "enabled": True,
            "ietf-ip:ipv4": {
                "address": [
                    {"ip": "11.11.11.11", "netmask": "255.255.255.255"}
                ]
            }
        }
    }
    url = BASE + "/ietf-interfaces:interfaces/interface=Loopback11"
    put_interfaces(url, put_body)

    delete_interface(url)

    print("FINISHED")
main()




