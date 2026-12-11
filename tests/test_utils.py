from src.utils import to_int, to_str


class TestToStr:
    def test_ints(self):
        assert to_str([1, 2, 3]) == ["1", "2", "3"]

    def test_strings(self):
        assert to_str(["a", "b"]) == ["a", "b"]

    def test_empty(self):
        assert to_str([]) == []


class TestToInt:
    def test_strings(self):
        assert to_int(["1", "2", "3"]) == [1, 2, 3]

    def test_ints(self):
        assert to_int([1, 2]) == [1, 2]

    def test_empty(self):
        assert to_int([]) == []
