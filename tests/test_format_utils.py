from src.format_utils import clean_title, format_apps_for_display


class TestCleanTitle:
    def test_removes_pre_purchase_prefix(self):
        assert clean_title("Pre-Purchase Some Game") == "Some Game"

    def test_keeps_title_without_prefix(self):
        assert clean_title("Regular Game") == "Regular Game"

    def test_empty_string(self):
        assert clean_title("") == ""


class TestFormatAppsForDisplay:
    def test_formats_single_entry(self):
        data = [
            {
                "appid": 123,
                "title": "Pre-Purchase Test Game",
                "release": "Coming 2025",
                "rt_release_date": 1735689600,
            }
        ]
        result = format_apps_for_display(data)
        assert result[0]["title"] == "Test Game"
        assert result[0]["hidden_release"] == "January 01, 2025"
        assert result[0]["release"] == "Coming 2025"

    def test_truncates_long_title(self):
        long_title = "A" * 100
        data = [
            {
                "appid": 1,
                "title": long_title,
                "release": "TBA",
                "rt_release_date": 1735689600,
            }
        ]
        result = format_apps_for_display(data)
        assert len(result[0]["title"]) == 50

    def test_empty_list(self):
        assert format_apps_for_display([]) == []
