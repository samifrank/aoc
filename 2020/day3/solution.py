import math
from copy import deepcopy
from helpers.read_input import read_input_as_list


def main():
    input_lines = read_input_as_list(3)

    answer_1 = part_1(input_lines)
    print(f"Part 1: number of trees {answer_1}")

    answer_2 = part_2(input_lines)
    print(f"Part 2: 5 slopes checked, multiplied together = {answer_2}")


def part_1(input_lines: list[str], right=3, down=1) -> int:

    INC_POSITION = right
    tree = "#"

    tree_counter = 0

    for line in range(down, len(input_lines), down):
        check_line = input_lines[line]

        if INC_POSITION >= len(check_line):
            copy_of_input = deepcopy(check_line)
            num_copies_needed = math.ceil(INC_POSITION / len(check_line)) + 1
            check_line = copy_of_input * num_copies_needed

        if check_line[INC_POSITION] == tree:
            tree_counter += 1
        INC_POSITION += right

    return tree_counter


def part_2(input_lines: list[str]) -> int:
    slopes_to_check = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]  # (right, down)

    answer = 1

    for slope in slopes_to_check:
        num_trees = part_1(input_lines, slope[0], slope[1])
        answer *= num_trees

    return answer


if __name__ == "__main__":
    main()
