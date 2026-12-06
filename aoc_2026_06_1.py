from collections import defaultdict

with open("inputs/input_06.txt") as f:
    input = f.read().strip('\n').split('\n')

connections = defaultdict(list)

for a in input:
    conn_a = a.split('-')[0]
    conns_b = a.split('-')[1].split(",")
    for conn_b in conns_b:
        connections[conn_a].append(conn_b)
        connections[conn_b].append(conn_a)

while len(connections) > 1:
    outer_edges = [k for k,v in connections.items() if len(v) == 2]    
    outer_sides = [k for k,v in connections.items() if len(v) == 3]
    for i in outer_sides:
        vertices = connections[i] + []
        for j in vertices:
            connections[j].remove(i)
            connections[i].remove(j)
        connections.pop(i)
    for i in outer_edges:
        connections.pop(i)

print(list(connections.keys())[0])    
            
