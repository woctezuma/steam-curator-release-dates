import logging
import re
from typing import Union

import requests

from src.utils import to_int

logger = logging.getLogger(__name__)


def get_curator_url(curator_id: Union[str, int], list_id: Union[str, int]) -> str:
    return f"https://store.steampowered.com/curator/{curator_id}/list/{list_id}"


def parse_app_ids(html: str) -> list[str]:
    regex = re.compile(r"&quot;appid&quot;:(\d+),")
    return regex.findall(html)


def fetch_app_ids_from_curator_list(
    curator_id: Union[str, int], list_id: Union[str, int]
) -> list[int]:
    try:
        response = requests.get(url=get_curator_url(curator_id, list_id), timeout=30)
    except requests.RequestException as e:
        logger.error(f"Failed to fetch curator list: {e}")
        return []

    if response.ok:
        app_ids = parse_app_ids(html=response.text)
    else:
        logger.error(f"Failed to fetch curator list: HTTP {response.status_code}")
        app_ids = []

    return to_int(set(app_ids))
