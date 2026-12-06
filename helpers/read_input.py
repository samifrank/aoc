

def read_input_as_list(day_n: int, year:int = 2020, file_name: str = "input.txt") -> list[str]:
    with open(f"{year}/day{day_n}/{file_name}", "r") as file:
        return [line.strip() for line in file.readlines()]

def read_input_as_split_chars(day_n: int, year:int = 2020, file_name: str = "input.txt") -> list[str]:
    with open(f"{year}/day{day_n}/{file_name}", "r") as file:
        return [char for char in file.read()]

def read_input_as_batch(day_n: int, year:int = 2020, file_name: str = "input.txt") -> list[str]:
    with open(f"{year}/day{day_n}/{file_name}", "r") as file:
        blocks = file.read().split('\n\n')

        return [block.replace('\n', ' ').strip() for block in blocks]


def convert_to_int(num: str) -> int:
    return int(num)


def convert_to_int_lst(input_list: list[str]) -> list[int]:
    return [convert_to_int(num) for num in input_list]


def split_line(line: str, split_char: str) -> list[str]:
    return line.split(split_char)

def split_to_char_list(input_list:list[str]) -> list[list[str]]:
    return [list(row) for row in input_list]