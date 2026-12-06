from helpers.read_input import read_input_as_list

def main():
    input_lst = read_input_as_list(day_n=4, year=2026)
    
    print(f"part 1 result: {part_1(input_lst)}")

    print(f"part 2 result: {part_2(input_lst)}")

def part_1(input_lst: list[str]) -> int:
    instructions: int = 0
    
    for barcode in input_lst:
        instructions += shortest_pattern(barcode)
        
    return instructions

def part_2(input_lst: list[str]) -> int:
    as_one_instruction = ["".join(input_lst)]
    return part_1(as_one_instruction)

def shortest_pattern(line: str) -> int:
    known_bc_colors = [(i, co) for i, co in enumerate(line) if co != "?"]
    for length in range(1, len(line) + 1):
        if is_valid_length(known_bc_colors, length):
            return length
    return len(line)

def is_valid_length(known_bc_colors: list[tuple[int, str]], pattern_length: int) -> bool:
    if not known_bc_colors:
        return True
    bucket = {}
    for i, co in known_bc_colors:
        bucket_id = i % pattern_length
        if bucket_id not in bucket:
            bucket[bucket_id] = co
        elif bucket[bucket_id] != co:
            return False
    return True

if __name__ == "__main__":
    main()
