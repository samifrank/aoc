from helpers.read_input import read_input_as_list, split_to_char_list


def main():
    input_lst = split_to_char_list(read_input_as_list(day_n=3, year = 2026))
    
    test_lst = [
        ['#','.','.','.','#'],
        ['.','.','.','.','.'],
        ['.','.','#','.','#'],
        ['.','.','.','.','.'],
        ['#','.','#','.','#']
    ]
    
    tree_coordinates = {
        (r, c)
        for r, row in enumerate(input_lst)
        for c, char in enumerate(row)
        if char == '#'
    }

    count_square_trees = part_1(input_lst, tree_coordinates)
    print(f"Part 1: number of square trees in grid: {count_square_trees}")


def part_1(input_lst: list[str], tree_coordinates:set[int,int]) -> int:
    

    max_space = min(len(input_lst), len(input_lst[0]))
    print(f"max space: {max_space}")

    #assume each tree coordinate is top-left
    #each must check top-r, bottom-l and bottom-r
    count = 0
    for tree_row, tree_col in tree_coordinates: #top left
        # print(tree_row, tree_col)

        for space in range(1, max_space):
            top_right = (tree_row, tree_col + space) in tree_coordinates
            bottom_left = (tree_row + space, tree_col) in tree_coordinates
            bottom_right = (tree_row + space, tree_col + space) in tree_coordinates
            if top_right and bottom_left and bottom_right:
                # print("match")
                count += 1

    return count

if __name__ == "__main__":
    main()