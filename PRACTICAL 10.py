
rows = 3
cols = 3
gamma = 0.9
theta = 0.001

goal = (2, 2)

actions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

V = [[0 for _ in range(cols)] for _ in range(rows)]

def reward(state):
    if state == goal:
        return 10
    return -1

while True:
    delta = 0
    new_V = [row[:] for row in V]

    for r in range(rows):
        for c in range(cols):
            if (r, c) == goal:
                continue

            values = []

            for dr, dc in actions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    values.append(reward((nr, nc)) + gamma * V[nr][nc])
                else:
                    values.append(-1 + gamma * V[r][c])

            new_V[r][c] = max(values)
            delta = max(delta, abs(new_V[r][c] - V[r][c]))

    V = new_V

    if delta < theta:
        break

print("Optimal Value Function:")

for row in V:
    print(["{:.2f}".format(x) for x in row])
