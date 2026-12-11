from src.markdown_utils import (
    format_data_as_markdown,
    get_headers_line,
    get_separator_line,
)


class TestHeadersLine:
    def test_headers(self):
        line = get_headers_line()
        assert line == "|#|AppID|Title|Hidden date|Public date|"


class TestSeparatorLine:
    def test_separator(self):
        line = get_separator_line()
        assert line == "|---|---|---|---|---|"


class TestFormatDataAsMarkdown:
    def test_empty_data(self):
        lines = format_data_as_markdown([])
        assert len(lines) == 2
        assert lines[0].startswith("|#|")
        assert lines[1].startswith("|---|")

    def test_single_entry(self):
        data = [
            {
                "appid": 123,
                "title": "Test Game",
                "hidden_release": "January 01, 2025",
                "release": "Coming 2025",
            }
        ]
        lines = format_data_as_markdown(data)
        assert len(lines) == 3
        assert lines[2] == "|1|123|Test Game|January 01, 2025|Coming 2025|"

    def test_multiple_entries(self):
        data = [
            {
                "appid": 1,
                "title": "Game A",
                "hidden_release": "January 01, 2025",
                "release": "2025",
            },
            {
                "appid": 2,
                "title": "Game B",
                "hidden_release": "February 01, 2025",
                "release": "2025",
            },
        ]
        lines = format_data_as_markdown(data)
        assert len(lines) == 4
        assert lines[2].startswith("|1|1|")
        assert lines[3].startswith("|2|2|")
