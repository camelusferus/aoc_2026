from collections import defaultdict

with open("inputs/input_06_demo.txt") as f:
    input = f.read().strip('\n').split('\n')

connections = defaultdict(list)
field = defaultdict(dict)

for a in input:
    conn_a = a.split('-')[0]
    conns_b = a.split('-')[1].split(",")
    for conn_b in conns_b:
        connections[conn_a].append(conn_b)
        connections[conn_b].append(conn_a)

outer_edges = [k for k,v in connections.items() if len(v) == 2]
outer_sides = [k for k,v in connections.items() if len(v) == 3]
inner_nodes = set([k for k,v in connections.items() if len(v) == 4])
coord_x = 0
coord_y = 0
new_cords = ["+x","+y","-x","-y"]
start_node = outer_edges[0]
placed_nodes = {start_node, }
field[coord_y][coord_x] = start_node
coord_x = 1
new_node = list(set(outer_sides) & set(connections[start_node]))[0]

#pprint(field)

while True:
    field[coord_y][coord_x] = new_node
    placed_nodes.add(new_node)
    new_nodes = set(connections[new_node]) - inner_nodes - placed_nodes
    if len(new_nodes) == 0:
        break
    assert len(new_nodes) == 1
    new_node = new_nodes.pop()
    match new_cords[0]:
        case '+x':
            coord_x += 1
        case '-x':
            coord_x -= 1
        case '+y':
            coord_y += 1
        case '-y':
            coord_y -= 1
    if new_node in outer_edges:
        new_cords = new_cords[1:]

for i in range(1,len(field)-1):
    for j in range(1,len(field[0])-1):
        left = field[i][j-1]
        top = field[i-1][j]
        node = [k for k,v in connections.items() if {left,top}.issubset(set(v)) and k not in placed_nodes][0]
        field[i][j] = node
        placed_nodes.add(node)

for i,row in field.items():
    for j,cell in row.items():
        if cell in ['1', '2', '3', '7']: # demo
            print(f"value {cell} in x{j} y{i}")        
            print("use a preferred geometrical drawing tool to reproject 2026")
