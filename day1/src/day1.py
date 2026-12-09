from math import prod


def read_file(fp: str):
    with open(fp, "r", encoding="utf-8") as file:
        content = [int(line.strip()) for line in file]

    return content


def calculate_most_common(nums: list[int]):
    num_dict = {}

    for i in nums:
        num_dict[i] = num_dict.get(i, 0) + 1

    by_value = dict(sorted(num_dict.items(), key=lambda item: item[1], reverse=True))

    print(by_value)

    return list(by_value.keys())


if __name__ == "__main__":
    # input_nums = read_file("day1/tests/example1.txt")
    input_nums = read_file("day1/example1.txt")
    ordered_keys = calculate_most_common(input_nums)

    final_res = prod(ordered_keys[:3])

    print("The largest final result is ", final_res)

    smallest_3 = ordered_keys[-3:]

    print("The smallest final result is ", prod(smallest_3))
