import heapq  

# A* Search Algorithm
def a_star(graph, heuristic, start, goal):
    open_list = []
    heapq.heappush(open_list, (heuristic[start], 0, start, [start]))

    visited = set()
    nodes_expanded = 0

    while open_list:                      
        f, g, current, path = heapq.heappop(open_list)  

        if current in visited:            
            continue

        visited.add(current)
        nodes_expanded += 1

        if current == goal:               
            return path, g, nodes_expanded

        for neighbor, cost in graph[current]:
            if neighbor not in visited:
                new_g = g + cost                      
                new_f = new_g + heuristic[neighbor]   
                heapq.heappush(
                    open_list,
                    (new_f, new_g, neighbor, path + [neighbor])
                )

    return None, 0, nodes_expanded        


graph = {}
n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node name: ").upper()
    graph[node] = []
    edges = int(input("Enter number of neighbours: "))
    for j in range(edges):
        neighbor = input("Enter neighbour: ").upper()
        cost = int(input("Enter edge cost: "))
        graph[node].append((neighbor, cost))

heuristic = {}
print("\nEnter heuristic values:")
for node in graph:
    heuristic[node] = int(input(f"h({node}): "))

start = input("\nEnter initial node: ").upper()
goal = input("Enter goal node: ").upper()

path, cost, expanded = a_star(graph, heuristic, start, goal)

print("\n--- A* SEARCH RESULT ---")
if path:
    print("Optimal Path:", " -> ".join(path))
    print("Total Path Cost:", cost)
else:
    print("No path found")

print("Nodes Expanded:", expanded)
