import logging
from typing import Any, Iterable, Union

import requests

from src.utils import to_str

logger = logging.getLogger(__name__)

STEAM_API_URL = "https://store.steampowered.com/broadcast/ajaxgetbatchappcapsuleinfo"


def fetch_app_info(app_ids: Iterable[Union[str, int]]) -> Any:
    concatenated_app_ids = ",".join(to_str(app_ids))

    try:
        response = requests.get(
            url=STEAM_API_URL,
            params={"appids": concatenated_app_ids},
            timeout=30,
        )
    except requests.RequestException as e:
        logger.error(f"Failed to fetch app info: {e}")
        return {"apps": []}

    if response.ok:
        data = response.json()
    else:
        logger.error(f"Failed to fetch app info: HTTP {response.status_code}")
        data = {"apps": []}

    return data
