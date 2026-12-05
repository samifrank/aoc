from helpers.read_input import read_input_as_list


def main():
    input_lines = read_input_as_list(8)
    instructions = {
        index: line.split(" ") for index, line in
        enumerate(input_lines) if line != ""
    }

    answer_1 = part_1(instructions)
    print(f"Part 1: {answer_1}")

    answer_2 = part_2(instructions)
    print(f"Part 2: {answer_2}")


def part_1(instructions: dict[int, list[str]], p2: bool = False) -> int:
    accumulator = 0
    visited_instructions = set()

    instruction_under_consideration = (0, instructions[0])
    index = instruction_under_consideration[0]

    while index not in visited_instructions and index < len(instructions) - 1:
        instruction = instruction_under_consideration[1]
        visited_instructions.add(index)

        if instruction[0] == "acc":
            accumulator += int(instruction[1])
            index += 1
        elif instruction[0] == "jmp":
            index += int(instruction[1])
        elif instruction[0] == "nop":
            index += 1

        instruction_under_consideration = (index, instructions[index])
        # print(f"instruction_under_consideration: {instruction_under_consideration}")

    if p2 is True and index == len(instructions) - 1:
        print("we hit the end of the instructions")
        return accumulator
    elif p2 is True and index != len(instructions) - 1:
        return None
    else:
        return accumulator


def part_2(instructions: dict[int, list[str]]) -> int:

    for index, instruction in instructions.items():
        if instruction[0] == "jmp":
            instructions[index][0] = "nop"
            result = part_1(instructions, True)
            if result is not None:
                return result
            instructions[index][0] = "jmp"
        elif instruction[0] == "nop":
            instructions[index][0] = "jmp"
            result = part_1(instructions, True)
            if result is not None:
                return result
            instructions[index][0] = "nop"
    return None


if __name__ == "__main__":
    main()
