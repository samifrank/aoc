from helpers.read_input import read_input_as_batch


def main():
    input_groups = read_input_as_batch(6)

    answer_1 = part_1(input_groups)
    print(f"Part 1: Sum of all groups distinct 'yes's: {answer_1}")

    answer_1 = part_2(input_groups)
    print(f"Part 2: Sum of groups shared 'yes's: {answer_1}")


def part_2(input_groups: list[str]) -> int:
    sum_group_shared_yes = 0
    for group in input_groups:
        list_person_answer_sets = []
        group_answers = group.split(" ")

        for person_answers in group_answers:
            person_set = set()
            for char in person_answers:
                person_set.add(char)
            list_person_answer_sets.append(person_set)

        set_intersection = set.intersection(*list_person_answer_sets)
        sum_group_shared_yes += len(set_intersection)

    return sum_group_shared_yes


def part_1(input_groups: list[str]) -> int:
    sum_groups_yes = 0
    for group in input_groups:
        set_yes = set()
        group_answers = group.split(" ")

        for question in group_answers:
            for char in question:
                set_yes.add(char)

        sum_groups_yes += len(set_yes)

    return sum_groups_yes


if __name__ == "__main__":
    main()
