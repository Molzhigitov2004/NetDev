import json

raw = '{"device": "C8K1", "vlans": [{"id": 10, "name": "USERS"}, {"id": 20, "name": "VOICE"}]}'
data = json.loads(raw)

for vlan in data["vlans"]:
    if vlan["id"] > 15:
        print(vlan["name"])
        
print(data["vlans"][0]["name"].lower())
print(len(data))
