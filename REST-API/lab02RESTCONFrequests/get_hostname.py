import requests
import urllib3

urllib3.disable_warnings()

device_ip = "192.168.197.147"
url = f"https://{device_ip}/restconf/data/Cisco-IOS-XE-native:native/hostname"
headers = {"Accept": "application/yang-data+json"}
auth = ("admin", "cisco")
timeout = 10


def get():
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
        print(response.json())
    except requests.exceptions.HTTPError as error:
        print(f"HTTP error: {error}")
    except Exception as exception:
        print(f"Something went wrong: {exception}")


def main():
    get()


main()
