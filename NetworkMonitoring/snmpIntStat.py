#!/usr/bin/env python3
import asyncio
import json
from datetime import datetime, timezone
from pysnmp.hlapi.v3arch.asyncio import *

HOST = "192.168.197.11"
COMMUNITY = "READ_ONLY"
IN_OID  = "1.3.6.1.2.1.31.1.1.1.6.1"     # bytes received on Gi0/0
OUT_OID = "1.3.6.1.2.1.31.1.1.1.10.1"    # bytes sent on Gi0/0


async def main():
    # 1. Ask the router for both counters
    err_ind, err_stat, err_idx, var_binds = await get_cmd(
        SnmpEngine(),
        CommunityData(COMMUNITY),
        await UdpTransportTarget.create((HOST, 161)),
        ContextData(),
        ObjectType(ObjectIdentity(IN_OID)),
        ObjectType(ObjectIdentity(OUT_OID)),
    )

    # 2. Stop if something went wrong
    if err_ind:
        print("No answer:", err_ind)
        return
    if err_stat:
        print("SNMP error:", err_stat.prettyPrint())
        return

    # 3. Put the time and both values into one dictionary
    record = {
        "time": datetime.now(timezone.utc).isoformat(),
        "in_octets": int(var_binds[0][1]),     # value of the first OID
        "out_octets": int(var_binds[1][1]),    # value of the second OID
    }
    
    # 4. Add it as one line to the file
    with open("results.jsonl", "a") as f:
        f.write(json.dumps(record) + "\n")

asyncio.run(main())
