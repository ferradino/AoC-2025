from pathlib import Path


def read_input() -> [str]:
    file = Path("input.txt")
    contents = file.read_text()
    data = [line for line in contents.splitlines()]

    return data


def solve_p1(data: [str]) -> int:
    count: int = 0
    point: int = 50

    for d in data:
        dir: str = d[0]
        rotation: str = int(d[1:])

        if dir == 'L':
            point -= rotation
        elif dir == 'R':
            point += rotation

        if point % 100 == 0:
            count += 1

    return count


def solve_p2(data: [str]) -> int:
    count: int = 0
    point: int = 50

    for d in data:
        dir: str = d[0]
        rotation: int = int(d[1:])

        for _ in range(rotation):
            if dir == 'L':
                point = (point - 1 + 100) % 100
            elif dir == 'R':
                point = (point + 1) % 100

            if point == 0:
                count += 1

    return count


if __name__ == "__main__":
    input: [str] = read_input()

    answer_p1 = solve_p1(input)
    print(f"Answer to part 1: {answer_p1}")

    answer_p2 = solve_p2(input)
    print(f"Answer to part 2: {answer_p2}")
