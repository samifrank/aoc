import re
from collections import deque

from helpers.read_input import read_input_as_list, split_line


def exp_append(button: str, display_val: int) -> int:
    """Append val to the display_val as if typing it on a calculator.
    If display_val is 0, return val. Otherwise, append val to display_val.
    """

    val = int(re.findall(r"\d+", button)[0])
    if display_val == 0:
        return val
    else:
        return int(str(display_val) + str(val))


def exp_multiply(button: str, display_val: int) -> int:
    val = int(re.findall(r"\d+", button)[0])
    return val * display_val


def exp_divide(button: str, display_val: int) -> int:
    val = int(re.findall(r"\d+", button)[0])
    return display_val // val


def exp_replace(button: str, display_val: int) -> int:
    val_a, val_b = map(int, re.findall(r"\d+", button))
    as_str_disp = str(display_val)
    new_disp = as_str_disp.replace(str(val_a), str(val_b))
    return int(new_disp)


def exp_octal(_, display_val: int) -> int:
    oct_str = oct(display_val).replace("0o", "")
    return int(oct_str)


def exp_remove(_, display_val: int) -> int:
    if display_val < 10:
        return 0

    as_str_disp = str(display_val)
    return int(as_str_disp[:-1])


M_BUTTONS = {
    # regex pattern, operation
    r"\[\d\]": exp_append,
    r"\[\*\d\]": exp_multiply,
    r"\[/\d\]": exp_divide,
    r"\[\d->\d\]": exp_replace,
    r"\[oct\]": exp_octal,
    r"\[bksp\]": exp_remove,
}


def main():
    input_lst = split_line(read_input_as_list(day_n=5, year=2026)[0], " ")

    print(f"part 1 result: {part_1(input_lst)}")

    print(f"part 2 result: {part_2(input_lst)}")


def part_1(input_lst: list[str]) -> int:
    """
    Using at most 3 button presses, what numbers can be generated on the microwave?
    should be distinct numbers, added up at the end to get answer
    """

    generated_numbers = set()

    # generate a list of tuples. list contains all possible 3-button sequences
    three_button_sequences = [
        (input_lst[i], input_lst[j], input_lst[k])
        for i in range(len(input_lst))
        for j in range(len(input_lst))
        for k in range(len(input_lst))
    ]

    for seq in three_button_sequences:
        microwave_display = 0
        for button in seq:
            microwave_display = find_and_apply_operation(microwave_display, button)
        generated_numbers.add(microwave_display)

    return sum(generated_numbers)


def part_2(input_lst: list[str]) -> int:
    queue = deque([0])  # display start
    visited = set(queue)

    while queue:
        display_val = queue.popleft()
        # print(f"display_val: {display_val}, queue: {queue}")
        for button in input_lst:
            new_display = find_and_apply_operation(display_val, button)
            if new_display not in visited and new_display <= 9999:
                # print(f"valid new_display: {new_display}")
                visited.add(new_display)
                queue.append(new_display)

    return sum(visited)


def find_and_apply_operation(display_val: int, button: str) -> int:
    for pattern, operation in M_BUTTONS.items():
        if re.fullmatch(pattern, button):
            return operation(button, display_val)
    return display_val


if __name__ == "__main__":
    main()
