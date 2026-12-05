from helpers.read_input import read_input_as_list


def main():
    input_lines = read_input_as_list(5)

    answer_1 = part_1(input_lines)
    print(f"Part 1: Highest seat ID: {answer_1}")

    answer_2 = part_2(input_lines)
    print(f"Part 2: My boarding ID: {answer_2}")


def find_seat_id(boarding_pass: str) -> int:

    starting_list_rows = [i for i in range(0, 128)]
    starting_list_cols = [i for i in range(0, 8)]

    for i in range(0, 10):
        if i < 7:
            current_len = len(starting_list_rows)
            if boarding_pass[i] == "F":
                starting_list_rows = starting_list_rows[: (int(current_len / 2))]
            if boarding_pass[i] == "B":
                starting_list_rows = starting_list_rows[(int(current_len / 2)) :]
        if i >= 7:
            current_len = len(starting_list_cols)
            if boarding_pass[i] == "L":
                starting_list_cols = starting_list_cols[: (int(current_len / 2))]
            if boarding_pass[i] == "R":
                starting_list_cols = starting_list_cols[(int(current_len / 2)) :]

    seat_id = starting_list_rows[0] * 8 + starting_list_cols[0]

    return seat_id


def part_1(input_lines: list[str]) -> int:
    highest_seat_id = 0

    for boarding_pass in input_lines:
        seat_id = find_seat_id(boarding_pass)
        if seat_id > highest_seat_id:
            highest_seat_id = seat_id

    return highest_seat_id


def part_2(input_lines: list[str]) -> int:
    boarding_pass_ids = list[int]()

    for boarding_pass in input_lines:
        seat_id = find_seat_id(boarding_pass)
        boarding_pass_ids.append(seat_id)

    boarding_pass_ids = sorted(boarding_pass_ids)

    lowest_id = boarding_pass_ids[0]
    highest_id = boarding_pass_ids[-1]

    my_boarding_pass = 0
    for i in range(lowest_id, highest_id):
        if i not in boarding_pass_ids:
            my_boarding_pass = i

    return my_boarding_pass


if __name__ == "__main__":
    main()
