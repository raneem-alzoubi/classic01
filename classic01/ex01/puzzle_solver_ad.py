
import sys
import random
from collections import deque


GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def generate_puzzle():
    puzzle = list(GOAL)
    random.shuffle(puzzle)
    return tuple(puzzle)


def print_puzzle(state):
    for i in range(0, 9, 3):
        print(*state[i:i + 3])


def is_solvable(state):
    numbers = [n for n in state if n != 0]
    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    moves = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_zero = new_row * 3 + new_col

            new_state = list(state)
            new_state[zero], new_state[new_zero] = (
                new_state[new_zero],
                new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


def find_solutions(start):
    # First solution using DFS
    stack = [start]
    dfs_parent = {start: None}

    while stack:
        current = stack.pop()

        if current == GOAL:
            break

        for neighbor in reversed(get_neighbors(current)):
            if neighbor not in dfs_parent:
                dfs_parent[neighbor] = current
                stack.append(neighbor)

    def build_path(parent, current):
        path = []

        while current is not None:
            path.append(current)
            current = parent[current]

        return path[::-1]

    first_path = None

    if GOAL in dfs_parent:
        first_path = build_path(dfs_parent, GOAL)

    # Find all shortest paths using BFS
    queue = deque([start])
    distances = {start: 0}
    parents = {start: []}
    shortest_distance = None

    while queue:
        current = queue.popleft()
        current_distance = distances[current]

        if shortest_distance is not None:
            if current_distance >= shortest_distance:
                continue

        for neighbor in get_neighbors(current):
            new_distance = current_distance + 1

            if neighbor not in distances:
                distances[neighbor] = new_distance
                parents[neighbor] = [current]
                queue.append(neighbor)

            elif distances[neighbor] == new_distance:
                parents[neighbor].append(current)

            if neighbor == GOAL:
                shortest_distance = new_distance

    shortest_paths = []

    if GOAL in distances:
        def build_all_paths(current, path):
            if current == start:
                shortest_paths.append([start] + path[::-1])
                return

            for parent in parents[current]:
                build_all_paths(parent, path + [current])

        build_all_paths(GOAL, [])

    paths = []

    if first_path:
        paths.append(first_path)

    for path in shortest_paths:
        if path not in paths:
            paths.append(path)

    return paths

def main():
    if len(sys.argv) == 1:
        initial_state = generate_puzzle()

    elif len(sys.argv) == 10:
        try:
            initial_state = tuple(int(x) for x in sys.argv[1:])

            if sorted(initial_state) != list(range(9)):
                print("Invalid puzzle state!")
                return

        except ValueError:
            print("Invalid puzzle state!")
            return

    else:
        print("Usage: python puzzle_solver_ad.py [9 puzzle numbers]")
        return

    print("Initial state of the puzzle:")
    print_puzzle(initial_state)

    print("\nSolving the puzzle...")

    if not is_solvable(initial_state):
        print("\nPuzzle is unsolvable!")
        return

    paths = find_solutions(initial_state)

    if not paths:
        print("\nPuzzle is unsolvable!")
        return

    for path in paths:
        print(f"\nSolving in {len(path) - 1} moves")

    shortest_path = min(paths, key=len)

    print(
        f"\nShortest path found: "
        f"{len(shortest_path) - 1} moves"
    )

    for step, state in enumerate(shortest_path[1:], 1):
        print(f"\nStep {step}:")
        print_puzzle(state)


if __name__ == "__main__":
    main()
