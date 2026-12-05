from helpers.read_input import read_input_as_list, convert_to_int_lst


def main():
    input_list = convert_to_int_lst(read_input_as_list(1))

    num1, num2, answer = part_1(input_list)
    print("Part 1:")
    print(f"{num1} + {num2} = 2020, \
                 {num1} * {num2} = {answer}")

    num1, num2, num3, answer = part_2(input_list)
    print("Part 2:")
    print(f"{num1} + {num2} + {num3} = 2020, \
                 {num1} * {num2} * {num3} = {answer}")


def part_1(input_list: list[int]) -> tuple[int, int]:
    for num1 in input_list:
        for num2 in input_list:
            if num1 + num2 == 2020:
                answer = num1 * num2
                return num1, num2, answer


def part_2(input_list: list[int]) -> tuple[int, int, int]:
    for num1 in input_list:
        for num2 in input_list:
            for num3 in input_list:
                if num1 + num2 + num3 == 2020:
                    answer = num1 * num2 * num3
                    return num1, num2, num3, answer


if __name__ == "__main__":
    main()
