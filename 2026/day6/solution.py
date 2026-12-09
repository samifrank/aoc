from helpers.read_input import read_input_as_list, split_line


def main():
    input_list = read_input_as_list(day_n=6, year=2026)
    
    print(f"Part 1 result: {part_1(input_list)}")


def part_1(input_list: list[str]) -> int:
    
    connection_map = setup_connection_map(input_list)
    middle = find_middle(connection_map)
    return middle

def setup_connection_map(input_list: list[str]) -> dict[str, set[str]]:
    connection_map = {} # connectionId, set(connected connectionIds)
        
    for x in input_list:
        line_connections = split_line(x, ",")
        
        primary,secondary = line_connections[0].split("-")
        if primary not in connection_map:
            connection_map[primary] = set()
        if secondary not in connection_map:
            connection_map[secondary] = set()
        connection_map[primary].add(secondary)
        connection_map[secondary].add(primary)
        
        for remaining in line_connections[1:]:
            connection_map[primary].add(remaining)
            if remaining not in connection_map:
                connection_map[remaining] = set()
            connection_map[remaining].add(primary)
    return connection_map

def find_middle(connection_map: dict[str, set[str]]) -> str:
    
    remaining = {connection: set(connected_set) for connection, connected_set in connection_map.items()}
    
    while len(remaining) > 1:
        #find border connectionIds
        border = {connection for connection, connected_set in remaining.items() if len(connected_set) <=3}
    
        #remove border connection dict keys for the connection and its connected items
        for connection in border:
            for connected_set_item in remaining[connection]:
                remaining[connected_set_item].discard(connection) 
            del remaining[connection]
    
    return remaining.popitem()[0]
        
if __name__ == "__main__":
    main()