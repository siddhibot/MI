n = int(input("Enter number of states: "))  # how many places
states = []                                 # empty list
for i in range(n):                          # repeat n times
    states.append(input("Enter state: ").upper())

graph = {}                                  # empty dictionary
for state in states:
    graph[state] = []                       # no neighbours yet

e = int(input("Enter number of connections: "))
for i in range(e):
    a = input("Enter source: ").upper()
    b = input("Enter destination: ").upper()
    graph[a].append(b)                      # road a -> b
    graph[b].append(a)                      # road b -> a

start = input("Enter initial state: ").upper()
goal = input("Enter goal state: ").upper()

print("\n--- STATE SPACE ---")              # \n = blank line
for state in graph:
    print(state, "->", graph[state])

# ---------- BFS ----------
print("\n--- BFS ---")
queue = [start]                 # waiting to be explored
visited = []                    # already explored
parent = {start: None}          # start came from nowhere

while queue:                    # while something is waiting
    current = queue.pop(0)      # take the FIRST one
    if current not in visited:
        visited.append(current)
        if current == goal:     # == means "is equal to"
            break               # leave the loop
        for next_state in graph[current]:   # each neighbour
            if next_state not in visited and next_state not in queue:
                queue.append(next_state)
                parent[next_state] = current

print("BFS Traversal:", visited)

if goal in parent:              # did we ever discover the goal?
    path = []
    current = goal
    while current is not None:  # walk backwards to start
        path.append(current)
        current = parent[current]
    path.reverse()              # now start -> goal
    print("BFS Path:", " -> ".join(path))    # glue with arrows
    print("BFS Path Cost:", len(path) - 1)   # number of roads
else:
    print("No path found")

# ---------- DFS ----------
print("\n--- DFS ---")
stack = [start]
visited = []                    # reset for DFS
parent = {start: None}

while stack:
    current = stack.pop()       # take the LAST one
    if current not in visited:
        visited.append(current)
        if current == goal:
            break
        for next_state in reversed(graph[current]):
            if next_state not in visited:
                stack.append(next_state)
                if next_state not in parent:  # keep first discoverer
                    parent[next_state] = current

print("DFS Traversal:", visited)

if goal in parent:
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    print("DFS Path:", " -> ".join(path))
    print("DFS Path Cost:", len(path) - 1)
else:
    print("No path found")
