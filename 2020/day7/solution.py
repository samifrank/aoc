from helpers.read_input import read_input_as_list


def count_bags_inside(color: str, bag_levels: dict, memo: dict | None = None) -> int:
    """
    Total bags nested inside one bag of `color`, using each node's
    ``found_contents`` set of ``(quantity, child_color)``.
    """
    if memo is None:
        memo = {}
    if color in memo:
        return memo[color]
    entry = bag_levels.get(color)
    if not entry:
        memo[color] = 0
        return 0
    contents = entry.get("found_contents") or set()
    total = 0
    for qty, child in contents:
        total += qty * (1 + count_bags_inside(child, bag_levels, memo))
    memo[color] = total
    return total


def main():
    bag_regulations = read_input_as_list(7)

    answer_1 = part_1(bag_regulations)
    print(f"Part 1: bag colors that can contain a shiny gold bag: {answer_1}")

    answer_2 = part_2(bag_regulations)
    print(f"Part 2: bags required inside one shiny gold bag: {answer_2}")


def part_1(bag_regulations: list[str]) -> int:
    bag_colors = set()

    i = 0
    while i < 5:
        for regulation in bag_regulations:
            color_lst = regulation.split(" ")
            first_color = " ".join(color_lst[:2])
            contents = " ".join(color_lst[2:])
            if i == 0:
                if contents.__contains__("shiny gold"):
                    bag_colors.add(first_color)
            elif any(bag_color in contents for bag_color in bag_colors):
                bag_colors.add(first_color)
        i += 1

    return len(bag_colors)


def part_2(bag_regulations: list[str]) -> int:
    bag_levels = {
        'shiny gold': {"found_contents": set()}
                }

    while True:
        size_before = len(bag_levels)
        for regulation in bag_regulations:
            color_lst = regulation.split(" ")
            first_color = " ".join(color_lst[:2])
            contents = " ".join(color_lst[2:])
            if first_color in bag_levels.keys():
                print(f" found nest: first color: {first_color}, contents: {contents}")
                for i in range(4, len(color_lst), 4):
                    if color_lst[i] == 'no':
                        continue
                    bag_number = int(color_lst[i])
                    bag_color = f"{color_lst[i+1]} {color_lst[i+2]}"
                    bag_levels[first_color]["found_contents"].add((bag_number, bag_color))
                    if bag_color not in bag_levels.keys():
                        bag_levels[bag_color] = {
                            "found_contents": set(),
                        }
        if len(bag_levels) == size_before:
            break

    print(f"bag_levels final: {bag_levels}")

    return count_bags_inside("shiny gold", bag_levels)


if __name__ == "__main__":
    main()
