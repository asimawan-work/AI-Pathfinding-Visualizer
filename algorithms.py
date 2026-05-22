from collections import deque
from queue import PriorityQueue


def bfs(grid, start, end):

    rows = len(grid)
    cols = len(grid[0])

    queue = deque([start])

    visited = set()
    visited.add(start)

    parent = {}

    while queue:

        current = queue.popleft()

        if current == end:
            return reconstruct_path(parent, end)

        row, col = current

        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]

        for dr, dc in directions:

            nr = row + dr
            nc = col + dc

            neighbor = (nr, nc)

            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr][nc] != "wall"
                and neighbor not in visited
            ):

                visited.add(neighbor)

                parent[neighbor] = current

                queue.append(neighbor)

    return []


def dfs(grid, start, end):

    rows = len(grid)
    cols = len(grid[0])

    stack = [start]

    visited = set()

    parent = {}

    while stack:

        current = stack.pop()

        if current == end:
            return reconstruct_path(parent, end)

        if current in visited:
            continue

        visited.add(current)

        row, col = current

        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]

        for dr, dc in directions:

            nr = row + dr
            nc = col + dc

            neighbor = (nr, nc)

            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr][nc] != "wall"
            ):

                if neighbor not in visited:

                    parent[neighbor] = current

                    stack.append(neighbor)

    return []


def heuristic(a, b):

    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, end):

    rows = len(grid)
    cols = len(grid[0])

    pq = PriorityQueue()

    pq.put((0, start))

    g_score = {}

    parent = {}

    g_score[start] = 0

    while not pq.empty():

        current = pq.get()[1]

        if current == end:
            return reconstruct_path(parent, end)

        row, col = current

        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]

        for dr, dc in directions:

            nr = row + dr
            nc = col + dc

            neighbor = (nr, nc)

            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr][nc] != "wall"
            ):

                temp_g = g_score[current] + 1

                if (
                    neighbor not in g_score
                    or temp_g < g_score[neighbor]
                ):

                    parent[neighbor] = current

                    g_score[neighbor] = temp_g

                    f_score = (
                        temp_g +
                        heuristic(neighbor, end)
                    )

                    pq.put((f_score, neighbor))

    return []


def reconstruct_path(parent, current):

    path = []

    while current in parent:

        path.append(current)

        current = parent[current]

    path.reverse()

    return path