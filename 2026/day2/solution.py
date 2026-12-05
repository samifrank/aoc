from helpers.read_input import read_input_as_split_chars

WAYPOINTS = ['r','o','y','g','b','v']

def main():
    input_lst = read_input_as_split_chars(day_n=2, year=2026)
    # input_lst_test = ['r','o','y','g','b','v','r','o','y','g','b','v','r','o','y','g','b','v']

    p1_answer = part_1(input_lst)
    print(f"part_1: distance traveled: {p1_answer}")

    part_2_input = part_2(input_lst)
    p2_answer = part_1(part_2_input)
    print(f"part_2: longest distance traveled if rearanged: {p2_answer}")
    

def part_1(input_lst: list[str]) -> int:

    """
    Compute distance traveled:

    if positional difference == 0 i.e 'r' - 'r' -> traveled len(WAYPOINTS)
    if positional difference is negative i.e 'b' - 'v' -> len(WAYPOINTS) + pos_dif
    """
    distance_traveled = 0
    previous = 'r'
    for i in input_lst:
        pos_distance = WAYPOINTS.index(i) - WAYPOINTS.index(previous)
        if pos_distance == 0:
            distance_traveled += len(WAYPOINTS)
        elif pos_distance < 0:
            distance_traveled += (len(WAYPOINTS) + pos_distance)
        else:
            distance_traveled += pos_distance
        previous = i

    return distance_traveled

def part_2(input_lst: list[str]) -> list[str]:
    """rearange initial list to higest distance to travel
        position will always start at waypoint 'r'
    """
    longest_distance_lst = []
    r_count = input_lst.count('r')
    for _ in range(r_count):
        longest_distance_lst.append('r')

    for element in WAYPOINTS[-1:0:-1]:
        element_count = input_lst.count(element)
        # print(f"element: {element}, count: {element_count}")
        for _ in range(element_count):
            longest_distance_lst.append(element)

    # print(longest_distance_lst)
    return longest_distance_lst

if __name__ == "__main__":
    main()