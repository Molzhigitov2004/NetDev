import json, requests
import urllib3

urllib3.disable_warnings()

def get():
    device_ip = "192.168.197.147"
    url = f"https://{device_ip}/restconf/data/ietf-interfaces:interfaces"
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

def put():
    device_ip = "192.168.197.147"
    url = f"https://{device_ip}/restconf/data/ietf-interfaces:interfaces/interface=Loopback10"
    headers = {
        "Accept": "application/yang-data+json",
        "Content-Type": "application/yang-data+json"
    }
    auth = ("admin", "cisco")
    timeout = 10
    content_type = {"Content-Type": "application/yang-data+json"}
    data = {
        "ietf-interfaces:interface": {
            "name": "Loopback10",
            "type": "iana-if-type:softwareLoopback",
            "enabled": True,
            "ietf-ip:ipv4": {
              "address": [
                {
                  "ip": "10.10.10.1",
                  "netmask": "255.255.255.255"
                }
              ]
            },
            "ietf-ip:ipv6": {}
        }
    }
    data = json.dumps(data)
    try:
        response = requests.put(
            url,
            headers=headers,
            auth=auth,
            data = data,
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
        
def patch():
    device_ip = "192.168.197.147"
    url = f"https://{device_ip}/restconf/data/ietf-interfaces:interfaces/interface=Loopback10"
    headers = {
        "Accept": "application/yang-data+json",
        "Content-Type": "application/yang-data+json"
    }
    auth = ("admin", "cisco")
    timeout = 10
    content_type = {"Content-Type": "application/yang-data+json"}
    data = {
        "ietf-interfaces:interface": {
            "description": "sussy"
        }
    }
    data = json.dumps(data)
    try:
        response = requests.patch(
            url,
            headers=headers,
            auth=auth,
            data = data,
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

def post():
    device_ip = "192.168.197.147"
    url = f"https://{device_ip}/restconf/data/ietf-interfaces:interfaces/"
    headers = {
        "Accept": "application/yang-data+json",
        "Content-Type": "application/yang-data+json"
    }
    auth = ("admin", "cisco")
    timeout = 10
    content_type = {"Content-Type": "application/yang-data+json"}
    data = {
        "ietf-interfaces:interface": {
            "name": "Loopback11",
            "type": "iana-if-type:softwareLoopback",
            "enabled": True,
            "ietf-ip:ipv4": {
              "address": [
                {
                  "ip": "11.11.11.11",
                  "netmask": "255.255.255.255"
                }
              ]
            },
            "ietf-ip:ipv6": {}
        }
    }
    data = json.dumps(data)
    try:
        response = requests.post(
            url,
            headers=headers,
            auth=auth,
            data = data,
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

def delete():
    device_ip = "192.168.197.147"
    url = f"https://{device_ip}/restconf/data/ietf-interfaces:interfaces/interface=Loopback10"
    headers = {
        "Accept": "application/yang-data+json",
        "Content-Type": "application/yang-data+json"
    }
    auth = ("admin", "cisco")
    timeout = 10
    content_type = {"Content-Type": "application/yang-data+json"}
    try:
        response = requests.delete(
            url,
            headers=headers,
            auth=auth,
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
    #put()
    #patch()
    #post()
    delete()
    get()


main()
