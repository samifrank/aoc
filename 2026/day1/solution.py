
from helpers.read_input import read_input_as_list, convert_to_int_lst


def main():
    input_list = convert_to_int_lst(read_input_as_list(day_n=1, year = 2026))
    
    count_instances = dict()
    for x in input_list:
        if x in count_instances:
            count_instances[x] +=1
        else:
            count_instances[x] = 1

    answer1 = part_1(count_instances)
    print(f"part 1 solution: {answer1}")

    answer2 = part_2(count_instances)
    print(f"part 2 solution: {answer2}")



def part_1(count_instances: dict) -> int:
    top_three = find_occurance(count_instances, 3, is_top=True)
    return multiply_occurance(top_three)

def part_2(count_instances: dict) -> int:
    min_three = find_occurance(count_instances, 3, is_top=False)
    return multiply_occurance(min_three)

def find_occurance(count_instances: dict, n: int = 3, is_top: bool = True) -> list[tuple[int,int]]:
    items = []
    for _ in range(n):
        if is_top:
            item = max(count_instances.items(), key=lambda x: x[1])
        else:
            item = min(count_instances.items(), key=lambda x: x[1])
        items.append(item)
        del count_instances[item[0]]
    return items

def multiply_occurance(occurances: list[tuple[int,int]]) -> int:
    multiplied = 1
    for num, _ in occurances:
        multiplied *= num
    return multiplied 


if __name__ == "__main__":
    main()
