import asyncio
from pysnmp.hlapi.v3arch.asyncio import *

HOST = "192.168.197.11"
COMMUNITY = "READ_ONLY"

async def main():
    err_ind, err_stat, err_idx, var_binds = await get_cmd(
        SnmpEngine(),
        CommunityData(COMMUNITY),                                # v2c by default
        await UdpTransportTarget.create((HOST, 161)),
        ContextData(),
        ObjectType(ObjectIdentity("1.3.6.1.2.1.1.3.0")),       # sysUpTime
        ObjectType(ObjectIdentity("1.3.6.1.4.1.9.2.1.61.0")),  # Cisco contact info
    )

    if err_ind:                                                  # no answer at all
        print("No answer:", err_ind)
    elif err_stat:                                               # the device returned an error
        print("SNMP error:", err_stat.prettyPrint(), "at", err_idx)
    else:
        for name, val in var_binds:
            print(name.prettyPrint(), "=", str(val))

asyncio.run(main())
