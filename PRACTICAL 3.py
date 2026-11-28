
import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state):
    distance = 0

    for i, value in enumerate(state):
        if value != 0:
            goal_index = goal.index(value)
            x1, y1 = divmod(i, 3)
            x2, y2 = divmod(goal_index, 3)
            distance += abs(x1-x2) + abs(y1-y2)

    return distance

def get_neighbors(state):
    neighbors = []
    zero = state.index(0)
    row, col = divmod(zero, 3)

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            temp = list(state)
            temp[zero], temp[new_pos] = temp[new_pos], temp[zero]
            neighbors.append(tuple(temp))

    return neighbors

def astar(start):
    queue = [(heuristic(start), 0, start)]
    visited = set()

    while queue:
        f, cost, state = heapq.heappop(queue)

        if state == goal:
            print("Goal Reached!")
            print("Total Cost:", cost)
            return

        if state in visited:
            continue

        visited.add(state)

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                g = cost + 1
                h = heuristic(neighbor)
                heapq.heappush(queue, (g+h, g, neighbor))

    print("Solution not found")

astar(start)
