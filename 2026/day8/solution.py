def main():

    seed = "krdhjtcf"
    start_index = 1589
    pw_length = 16


    part_1_answer = part_1(seed, start_index, pw_length)
    print(f"part 1 password is: {part_1_answer}")
    

def part_1(seed: str, start_index: int, pw_length: int):
    generated_string = generate_string(seed, start_index + pw_length)
    return pull_password(generated_string, start_index - 1, pw_length)

def pull_password(generated_string: str, start_index: int, pw_length: int):
    return generated_string[start_index : start_index + pw_length]


def generate_string(seed: str, string_length: int) -> str:

    result = seed
    step_n = 0
    while len(result) < string_length:
        extend_by_step = result[step_n : step_n + step_n + 1]
        reversed_by_step = extend_by_step[::-1]
        result += reversed_by_step
        step_n += 1

    return result


if __name__ == "__main__":
    main()
