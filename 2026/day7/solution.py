import copy
from pprint import pprint

from helpers.read_input import read_input_as_list

INSTRUCTIONS_BASE: dict[str, str] = {
    "x_coord": None,
    "y_coord": None,
    "coord_final": False,
    "between_instr": [],  # [reference_coord1, reference_coord2]
    "relative_instr": [],  # [x_coord, y_coord, reference_coord]
}


def main():
    input_list = read_input_as_list(day_n=7, year=2026)

    print(f"Part 1 result: {part_1(input_list)}")


def part_1(input_list: list[str]) -> str:
    instructions_parsed = parse_instructions(input_list)

    while not instructions_parsed["SHOVEL"]["coord_final"]:
        for coord, data in instructions_parsed.items():
            if data["coord_final"]:
                continue
            if data["between_instr"] and all(
                instructions_parsed[ref]["coord_final"] for ref in data["between_instr"]
            ):
                x1, y1 = (
                    instructions_parsed[data["between_instr"][0]]["x_coord"],
                    instructions_parsed[data["between_instr"][0]]["y_coord"],
                )
                x2, y2 = (
                    instructions_parsed[data["between_instr"][1]]["x_coord"],
                    instructions_parsed[data["between_instr"][1]]["y_coord"],
                )
                instructions_parsed[coord]["x_coord"] = (x1 + x2) // 2
                instructions_parsed[coord]["y_coord"] = (y1 + y2) // 2
                instructions_parsed[coord]["coord_final"] = True
            if (
                data["relative_instr"]
                and instructions_parsed[data["relative_instr"][2]]["coord_final"]
            ):
                x_offset, y_offset, ref_coord = data["relative_instr"]
                x_offset, y_offset = int(x_offset), int(y_offset)
                instructions_parsed[coord]["x_coord"] = (
                    instructions_parsed[ref_coord]["x_coord"] + x_offset
                )
                instructions_parsed[coord]["y_coord"] = (
                    instructions_parsed[ref_coord]["y_coord"] + y_offset
                )
                instructions_parsed[coord]["coord_final"] = True

    return f"{instructions_parsed['SHOVEL']['x_coord']},{instructions_parsed['SHOVEL']['y_coord']}"


def parse_instructions(input_list: list[str]) -> dict[str, str]:
    instructions_parsed: dict[str, str] = {}
    for line in input_list:
        main_coord = line.split(" ")[0]
        if main_coord not in instructions_parsed:
            instructions_parsed[main_coord] = copy.deepcopy(INSTRUCTIONS_BASE)

        specific_coord = " is at "
        between_coord = " is between "  # is between x and y

        if specific_coord in line:
            # RKBN is at 15886,12462
            _, coords = line.split(specific_coord)
            (
                instructions_parsed[main_coord]["x_coord"],
                instructions_parsed[main_coord]["y_coord"],
            ) = map(int, coords.split(","))
            instructions_parsed[main_coord]["coord_final"] = True
        elif between_coord in line:
            # TCFQQ is between DVKMFN and DGPR
            _, value = line.split(between_coord)
            value = value.split(" and ")
            instructions_parsed[main_coord]["between_instr"] = value
            for ref_coord in value:
                if ref_coord not in instructions_parsed:
                    instructions_parsed[ref_coord] = copy.deepcopy(INSTRUCTIONS_BASE)
        else:
            # RNMDP is +71,+200 from H
            _, value = line.split(" is ")
            coords, reference_coord = value.split(" from ")
            x_coord, y_coord = coords.split(",")
            instructions_parsed[main_coord]["relative_instr"] = [
                x_coord,
                y_coord,
                reference_coord,
            ]
            if reference_coord not in instructions_parsed:
                instructions_parsed[reference_coord] = copy.deepcopy(INSTRUCTIONS_BASE)

    # pprint(list(instructions_parsed.items())[:5])
    return instructions_parsed


if __name__ == "__main__":
    main()
