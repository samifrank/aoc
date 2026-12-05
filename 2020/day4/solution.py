from helpers.read_input import read_input_as_batch
import re


def main():
    input_lines = read_input_as_batch(4)

    answer_1 = part_1(input_lines)
    print(f"Part 1: Number of valid passports is {answer_1}")

    answer_2 = part_2(input_lines)
    print(f"Part 2: Number of valid and verified passports is {answer_2}")


def required_fields_present(passport: list[str]) -> tuple[bool, list[str]]:
    """
    Returns: Tuple: bool if required fields are present,
     list of elements key:val
    """
    valid = False

    REQ_IDENTIFIERS = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}

    elements = passport.split(" ")
    identifiers = [identifier.split(":")[0] for identifier in elements]

    set_dif = REQ_IDENTIFIERS - set(identifiers)

    if len(set_dif) == 0:
        valid = True

    return valid, elements


def elements_verified(elements: list[str]) -> bool:
    for element in elements:
        identifier, value = element.split(":")

        if identifier == "byr":
            if int(value) < 1920 or int(value) > 2002:
                return False
        if identifier == "iyr":
            if int(value) < 2010 or int(value) > 2020:
                return False
        if identifier == "eyr":
            if int(value) < 2020 or int(value) > 2030:
                return False
        if identifier == "hgt":
            is_cm = value.__contains__("cm")
            is_inch = value.__contains__("in")

            if is_cm:
                cm = int(value.replace("cm", ""))
                if cm < 150 or cm > 193:
                    return False
            if is_inch:
                inch = int(value.replace("in", ""))
                if inch < 59 or inch > 76:
                    return False
            if not is_cm and not is_inch:
                return False

        if identifier == "hcl":
            if not re.fullmatch(r"#[0-9a-f]{6}", value):
                return False

        if identifier == "ecl":
            if value not in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]:
                return False

        if identifier == "pid":
            if not re.fullmatch(r"\d{9}", value):
                return False
    return True


def part_1(input_lines: list[str]) -> int:
    """
    byr (Birth Year)
    iyr (Issue Year)
    eyr (Expiration Year)
    hgt (Height)
    hcl (Hair Color)
    ecl (Eye Color)
    pid (Passport ID)
    cid (Country ID) - NOT required

    """

    count_valid_passports = 0

    for passport in input_lines:
        valid, _ = required_fields_present(passport)
        if valid:
            count_valid_passports += 1
    return count_valid_passports


def part_2(input_lines: list[str]) -> int:
    count_verified_passports = 0

    for passport in input_lines:
        valid, elements = required_fields_present(passport)

        if valid and elements_verified(elements):
            count_verified_passports += 1

    return count_verified_passports


if __name__ == "__main__":
    main()
