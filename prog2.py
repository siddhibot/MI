from collections import deque

# Take user input
def get_input():
    print("Enter state row-wise (0 for blank):")
    return [list(map(int, input().split())) for _ in range(3)]


# BFS Algorithm
def bfs(start, goal):
    q = deque([(start, [])])
    visited = {str(start)}

    while q:
        state, path = q.popleft()

        if state == goal:
            return path

        r, c = next((i,j) for i in range(3)
                    for j in range(3) if state[i][j] == 0)

        for dr, dc, move in [
            (-1,0,"UP"),
            (1,0,"DOWN"),
            (0,-1,"LEFT"),
            (0,1,"RIGHT")
        ]:
            nr, nc = r+dr, c+dc

            if 0 <= nr < 3 and 0 <= nc < 3:
                new = [row[:] for row in state]

                new[r][c], new[nr][nc] = new[nr][nc], new[r][c]

                if str(new) not in visited:
                    visited.add(str(new))
                    q.append((new, path+[move]))

    return None


# Main Program
print("INITIAL STATE")
start = get_input()

print("GOAL STATE")
goal = get_input()

answer = bfs(start, goal)

if answer is None:
    print("No solution found")

else:
    print(f"\nSolved in {len(answer)} moves: {answer}")

    state = [row[:] for row in start]

    print("\nStep 0:")
    for row in state:
        print(row)

    moves = {
        "UP": (-1,0),
        "DOWN": (1,0),
        "LEFT": (0,-1),
        "RIGHT": (0,1)
    }

    for step, move in enumerate(answer, 1):
        r, c = next((i,j) for i in range(3)
                    for j in range(3) if state[i][j] == 0)

        dr, dc = moves[move]
        nr, nc = r+dr, c+dc

        state[r][c], state[nr][nc] = state[nr][nc], state[r][c]

        print(f"\nStep {step}:")
        for row in state:
            print(row)
