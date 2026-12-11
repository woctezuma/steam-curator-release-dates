import pytest

from src.curator_utils import get_curator_url, parse_app_ids


class TestGetCuratorUrl:
    def test_string_ids(self):
        url = get_curator_url("41397023", "86081")
        assert url == "https://store.steampowered.com/curator/41397023/list/86081"

    def test_int_ids(self):
        url = get_curator_url(41397023, 86081)
        assert url == "https://store.steampowered.com/curator/41397023/list/86081"


class TestParseAppIds:
    def test_single_app_id(self):
        html = '&quot;appid&quot;:123456,'
        assert parse_app_ids(html) == ["123456"]

    def test_multiple_app_ids(self):
        html = '&quot;appid&quot;:111,&quot;appid&quot;:222,&quot;appid&quot;:333,'
        assert parse_app_ids(html) == ["111", "222", "333"]

    def test_no_app_ids(self):
        html = "no app ids here"
        assert parse_app_ids(html) == []

    def test_ignores_non_appid_fields(self):
        html = '&quot;other&quot;:999,&quot;appid&quot;:42,&quot;foo&quot;:1,'
        assert parse_app_ids(html) == ["42"]
