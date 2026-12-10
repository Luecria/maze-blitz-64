import os
from collections import deque


def shortest_path(grid, width, size):
    start = grid.find(b"S")
    end = grid.find(b"E")
    # Walls are 1, unvisited open cells are 0, and visited cells hold
    # distance + 2. This removes the grid lookup from every neighbor check.
    distance = list(grid.translate(bytes.maketrans(b".SE#", b"\x00\x00\x00\x01")))
    distance[start] = 2
    queue = deque([start])
    pop = queue.popleft
    push = queue.append
    last_row = size - width

    while queue:
        cell = pop()
        if cell == end:
            return distance[cell] - 2
        steps = distance[cell] + 1

        neighbor = cell - width
        if cell >= width and distance[neighbor] == 0:
            distance[neighbor] = steps
            push(neighbor)

        neighbor = cell + width
        if cell < last_row and distance[neighbor] == 0:
            distance[neighbor] = steps
            push(neighbor)

        column = cell % width
        neighbor = cell - 1
        if column and distance[neighbor] == 0:
            distance[neighbor] = steps
            push(neighbor)

        neighbor = cell + 1
        if column < width - 1 and distance[neighbor] == 0:
            distance[neighbor] = steps
            push(neighbor)

    return -1


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(name for name in os.listdir(input_dir) if name.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as source:
        tokens = source.read().split()

    answers = []
    position = 1
    for _ in range(int(tokens[0])):
        rows = int(tokens[position])
        width = int(tokens[position + 1])
        position += 2
        grid = b"".join(tokens[position:position + rows])
        position += rows
        answers.append(str(shortest_path(grid, width, rows * width)))

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as target:
        target.write(("\n".join(answers) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
