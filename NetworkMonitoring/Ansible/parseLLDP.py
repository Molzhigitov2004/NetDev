#!/usr/bin/env python3
import glob
import os
import re
from graphviz import Graph

# 1. Read every file and collect the links
links = set()

for path in glob.glob("tmp/*_lldp_output.txt"):
    # tmp/R1_lldp_output.txt  ->  R1
    file_name = os.path.basename(path)
    router = file_name.split("_")[0]

    with open(path) as file:
        text = file.read()

    # "R2.lab.com     Gi0/2     120"  ->  R2
    neighbors = re.findall(r"(R\d+)\.lab\.com\s+Gi0/[0-9]\s", text)

    for neighbor in neighbors:
        # sorted: R1-R2 and R2-R1 become the same link
        link = tuple(sorted([router, neighbor]))
        links.add(link)

# 2. Draw the links
graph = Graph("My_Network", node_attr={"shape": "box"})

for first_router, second_router in sorted(links):
    graph.edge(first_router, second_router)

graph.render("topology", format="png", cleanup=True)
