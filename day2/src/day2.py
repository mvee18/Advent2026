import pandas as pd

repeating_seq = "roygbv"

seq_dict = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


# for each character in the program, the maximum needed length would be length(program) * repeating sequence string.
def read_file(fp: str):
    with open(fp, "r", encoding="utf-8") as file:
        content = [line.strip() for line in file]

    return "".join(content)


def create_repeating_sequence(n: int) -> str:
    return repeating_seq * n


def traverse_waypoint(program, waypoints):
    distance = 0
    previous_idx = 0
    cursor = 0

    # while cursor < len(waypoints):
    #     for cmd in program:
    #         print(cmd)

    #     cursor += 1

    for cmd in program:
        # update previous idx to cursor
        while waypoints[cursor] != cmd:
            # print(f"{cmd}: {waypoints[cursor]}")
            cursor += 1

        # print(f"Match {cmd} at index {cursor}")
        # print(f"Distance is {cursor - previous_idx}")
        distance += cursor - previous_idx
        previous_idx = cursor
        cursor += 1

    return distance


def create_distance_matrix(input_seq):
    seq_dist = []
    # current color
    for c_idx, c_color in enumerate(input_seq):
        dist_list = []
        # target color
        for t_idx, t_color in enumerate(input_seq):
            res = (c_idx - t_idx) % 6
            if res == 0:
                res = 6
            dist_list.append(res)
        seq_dist.append(dist_list)

    df = pd.DataFrame(seq_dist)
    df.index = list(input_seq)
    df.columns = list(input_seq)
    return df


def reorder_and_calc_distance(input_program, distance_df):
    value_count = {}
    for p in input_program:
        value_count[p] = value_count.get(p, 0) + 1

    # we want to travese the list of keys and then subtract one from its count until nothing remains
    key_set = set(value_count.keys())
    ordered_seq = []
    total_distance = 0
    cur_col = "r"

    # while there are keys with count > 0
    while any(v > 0 for v in value_count.values()):
        best_next_key = max(key_set, key=lambda k: distance_df.loc[k, cur_col])
        total_distance += distance_df.loc[best_next_key, cur_col]

        value_count[best_next_key] -= 1
        cur_col = best_next_key

        key_set = {k for k, v in value_count.items() if v > 0}

        ordered_seq.append(best_next_key)

    return ordered_seq, total_distance


if __name__ == "__main__":
    input_program = read_file("day2/example.txt")
    # input_program = "roygbvroygbvroygbv"

    # part I
    waypoints = create_repeating_sequence(len(input_program))
    print(f"Part 1 Distance: {traverse_waypoint(input_program, waypoints)}")

    # part II
    df = create_distance_matrix(repeating_seq)

    ordered_seq, total_distance = reorder_and_calc_distance(input_program, df)
    # print("".join(ordered_seq))
    print(f"Part 2 Distance: {total_distance}")
