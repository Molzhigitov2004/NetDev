import json, requests
import urllib3

urllib3.disable_warnings()

def get():
    device_ip = "192.168.197.149"
    url = f"https://{device_ip}/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet2"
    headers = {"Accept": "application/yang-data+json"}
    auth = ("admin", "cisco")
    timeout = 10
    try:
        response = requests.get(
            url,
            headers=headers,
            auth=auth,
            verify=False,
            timeout=timeout
        )
        print(f"Status code: {response.status_code}")
        print(f"Is OK?: {response.ok}")
        response.raise_for_status()
        print(json.dumps(response.json(), indent=2))
    except requests.exceptions.HTTPError as error:
        print(f"HTTP error: {error}")
    except Exception as exception:
        print(f"Something went wrong: {exception}")


def patch():
    device_ip = "192.168.197.149"
    url = f"https://{device_ip}/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet2"
    headers = {
        "Accept": "application/yang-data+json", 
        "Content-Type": "application/yang-data+json"
    }
    auth = ("admin", "cisco")
    timeout = 10
    data = {
        "ietf-interfaces:interface": {
            "description": "LAN - set by RESTCONF"
        }
    }
    data = json.dumps(data)
    try:
        response = requests.patch(
            url,
            headers=headers,
            auth=auth,
            data=data,
            verify=False,
            timeout=timeout
        )
        print(f"Status code: {response.status_code}")
        print(f"Is OK?: {response.ok}")
        response.raise_for_status()
    except requests.exceptions.HTTPError as error:
        print(f"HTTP error: {error}")
    except Exception as exception:
        print(f"Something went wrong: {exception}")
        

def main():
    get()
    print("--------------------------------------------")
    patch()
    print("--------------------------------------------")
    get()

main()
