from collections import Counter
from math import prod

from day1.src.day1 import calculate_most_common, read_file


class TestDay1:
    def test_one(self):
        input_list = read_file("day1/tests/example1.txt")

        wanted = [76, 57, 43]

        res = calculate_most_common(input_list)[:3]

        assert Counter(wanted) == Counter(res)

        final_prod = prod(res)

        assert final_prod == 186276

    def test_two(self):
        input_list = read_file("day1/tests/example1.txt")

        res = calculate_most_common(input_list)[-3:]

        wanted = [45, 78, 55]

        assert Counter(wanted) == Counter(res)

        final_prod = prod(res)

        assert final_prod == 193050
