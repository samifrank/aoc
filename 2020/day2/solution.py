from helpers.read_input import read_input_as_list, convert_to_int, split_line


def main():
    input_list = read_input_as_list(2)

    solution_p1 = part_1(input_list)
    print(f"Part 1: num valid passwords: {solution_p1}")

    solution_p2 = part_2(input_list)
    print(f"Part 2: num valid passwords: {solution_p2}")


def part_1(input_list: list[str]) -> int:
    valid_passwords = 0
    for line in input_list:
        policy, password = split_line(line, ": ")
        occurences, letter = split_line(policy, " ")
        min, max = split_line(occurences, "-")
        min = convert_to_int(min)
        max = convert_to_int(max)

        if min <= password.count(letter) <= max:
            valid_passwords += 1
    return valid_passwords


def part_2(input_list: list[str]):
    valid_passwords = 0
    for line in input_list:
        policy, password = split_line(line, ": ")
        occurences, letter = split_line(policy, " ")
        min, max = split_line(occurences, "-")
        first_pos = convert_to_int(min)
        second_pos = convert_to_int(max)

        # valid password if either position contains pw letter
        if (password[first_pos - 1] == letter
                or password[second_pos - 1] == letter):

            valid_passwords += 1

        # invalid password if BOTH positions contain pw letter
        if (password[first_pos - 1] == letter
                and password[second_pos - 1] == letter):

            valid_passwords -= 1

    return valid_passwords


if __name__ == "__main__":
    main()
