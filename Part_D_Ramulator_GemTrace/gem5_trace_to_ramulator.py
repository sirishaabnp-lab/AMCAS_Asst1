#!/usr/bin/env python3
# Convert a gem5 L2 memory-side protobuf packet trace (captured via
# --l2-mem-trace, CommMonitor+MemTraceProbe) into Ramulator2's LoadStoreTrace
# format ("LD <addr>" / "ST <addr>" per line).
#
# gem5's own util/decode_packet_trace.py only maps cmd==1 (ReadReq) and
# cmd==4 (WriteReq); everything else becomes "u". An L2's *memory-side* port
# on the classic (non-Ruby) cache model almost never emits plain ReadReq/
# WriteReq -- it emits ReadSharedReq/ReadExReq (fills) and WritebackDirty
# (dirty evictions), plus CleanEvict/UpgradeReq (no data movement, dropped).
# Indices below are from src/mem/packet.hh's Command enum.

import sys

sys.path.insert(0, "/home/sirisha/asst1/gem5/util")
import protolib
import packet_pb2

READ_CMDS = {1, 22, 24, 25}      # ReadReq, ReadExReq, ReadCleanReq, ReadSharedReq
WRITE_CMDS = {4, 7, 9, 16}       # WriteReq, WritebackDirty, WriteClean, WriteLineReq
DROP_CMDS = {10, 17}             # CleanEvict, UpgradeReq (no data movement)

def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <protobuf .gz input> <LoadStoreTrace output>")
        sys.exit(1)

    proto_in = protolib.openFileRd(sys.argv[1])

    magic = proto_in.read(4).decode()
    if magic != "gem5":
        print("Unrecognized file", sys.argv[1])
        sys.exit(1)

    header = packet_pb2.PacketHeader()
    protolib.decodeMessage(proto_in, header)

    counts = {"LD": 0, "ST": 0, "dropped": 0, "unknown": 0}
    packet = packet_pb2.Packet()

    with open(sys.argv[2], "w") as out:
        while protolib.decodeMessage(proto_in, packet):
            cmd = packet.cmd
            if cmd in READ_CMDS:
                out.write(f"LD {packet.addr}\n")
                counts["LD"] += 1
            elif cmd in WRITE_CMDS:
                out.write(f"ST {packet.addr}\n")
                counts["ST"] += 1
            elif cmd in DROP_CMDS:
                counts["dropped"] += 1
            else:
                counts["unknown"] += 1

    proto_in.close()
    total = counts["LD"] + counts["ST"]
    print(f"LD (reads):  {counts['LD']}")
    print(f"ST (writes): {counts['ST']}")
    print(f"total accesses written: {total}")
    print(f"dropped (CleanEvict/UpgradeReq): {counts['dropped']}")
    print(f"unknown cmd (not classified): {counts['unknown']}")

if __name__ == "__main__":
    main()
