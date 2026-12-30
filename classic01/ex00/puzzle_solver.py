import sys
import random
import heapq
from itertools import count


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


def heuristic(state):
    distance = 0

    for index, tile in enumerate(state):
        if tile == 0:
            continue

        goal_index = tile - 1

        current_row = index // 3
        current_col = index % 3

        goal_row = goal_index // 3
        goal_col = goal_index % 3

        distance += (
            abs(current_row - goal_row)
            + abs(current_col - goal_col)
        )

    return distance


def solve_puzzle(start):
    if not is_solvable(start):
        return None

    queue = []
    counter = count()

    heapq.heappush(
        queue,
        (heuristic(start), next(counter), 0, start)
    )

    came_from = {start: None}
    cost = {start: 0}

    while queue:
        _, _, current_cost, current = heapq.heappop(queue)

        if current == GOAL:
            path = []

            while current is not None:
                path.append(current)
                current = came_from[current]

            return path[::-1]

        for neighbor in get_neighbors(current):
            new_cost = current_cost + 1

            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                came_from[neighbor] = current

                priority = new_cost + heuristic(neighbor)

                heapq.heappush(
                    queue,
                    (priority, next(counter), new_cost, neighbor)
                )

    return None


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
        print("Usage: python puzzle_solver.py [9 puzzle numbers]")
        return

    print("Initial state of the puzzle:")
    print_puzzle(initial_state)

    print("\nSolving the puzzle...")

    solution = solve_puzzle(initial_state)

    if solution is None:
        print("\nPuzzle is unsolvable!")
        return

    steps = len(solution) - 1

    print(f"\nSolution found in {steps} steps.")

    for step, state in enumerate(solution[1:], 1):
        print(f"\nStep {step}:")
        print_puzzle(state)


if __name__ == "__main__":
    main()