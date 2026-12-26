import asyncio
from pysnmp.hlapi.v3arch.asyncio import *

HOST = "192.168.197.11"
COMMUNITY = "READ_ONLY"

async def main():
    async for err_ind, err_stat, err_idx, var_binds in walk_cmd(
            SnmpEngine(),
            CommunityData(COMMUNITY),
            await UdpTransportTarget.create((HOST, 161)),
            ContextData(),
            ObjectType(ObjectIdentity("1.3.6.1.2.1.2.2.1.2")),   # ifDescr
            lexicographicMode=False):                            # stop at the end of this branch
        if err_ind or err_stat:
            print("Error:", err_ind or err_stat.prettyPrint())
            break
        for name, val in var_binds:
            print("ifIndex", str(name).split(".")[-1], "=", str(val))

asyncio.run(main())
