from src.time_utils import to_formatted_date


class TestToFormattedDate:
    def test_known_timestamp(self):
        assert to_formatted_date(1735689600) == "January 01, 2025"

    def test_epoch_zero(self):
        assert to_formatted_date(0) == "January 01, 1970"

    def test_leap_year_date(self):
        assert to_formatted_date(951782400) == "February 29, 2000"
