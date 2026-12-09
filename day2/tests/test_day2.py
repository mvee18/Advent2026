from day2.src.day2 import (
    create_distance_matrix,
    create_repeating_sequence,
    read_file,
    reorder_and_calc_distance,
    repeating_seq,
    traverse_waypoint,
)


class TestDay1:
    def test_one(self):
        input_program = read_file("day2/example.txt")
        waypoints = create_repeating_sequence(len(input_program))

        wanted = 16

        dist = traverse_waypoint(input_program, waypoints)

        assert wanted == dist

    def test_two(self):
        input_program = read_file("day2/example2.txt")

        # waypoints = create_repeating_sequence(len(input_program))
        # print(traverse_waypoint(input_program, waypoints))

        df = create_distance_matrix(repeating_seq)

        _, total_distance = reorder_and_calc_distance(input_program, df)

        wanted_dist = 32
        assert total_distance == wanted_dist
