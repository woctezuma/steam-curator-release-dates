import argparse
import logging
from pathlib import Path

from src.curator_utils import fetch_app_ids_from_curator_list
from src.data_utils import CURATOR_CONTENT_FNAME
from src.export_utils import write_markdown_files
from src.json_utils import load_json, save_json
from src.steam_utils import fetch_app_info

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

DEFAULT_CURATOR_ID = "41397023"
DEFAULT_LIST_ID = "86081"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Query Steam API to display hidden release dates for a Curator list."
    )
    parser.add_argument(
        "--curator-id",
        default=DEFAULT_CURATOR_ID,
        help=f"Steam curator ID (default: {DEFAULT_CURATOR_ID})",
    )
    parser.add_argument(
        "--list-id",
        default=DEFAULT_LIST_ID,
        help=f"Curator list ID (default: {DEFAULT_LIST_ID})",
    )
    parser.add_argument(
        "--force-update",
        action="store_true",
        help="Force update of the JSON data even if it already exists",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    force_update = args.force_update

    if force_update or not Path(CURATOR_CONTENT_FNAME).exists():
        logger.info("Updating JSON.")
        app_ids = fetch_app_ids_from_curator_list(
            curator_id=args.curator_id,
            list_id=args.list_id,
        )
        app_info = fetch_app_info(app_ids)
        save_json(app_info, CURATOR_CONTENT_FNAME)
    else:
        app_info = load_json(CURATOR_CONTENT_FNAME)

    logger.info("Updating Markdown.")
    data = app_info["apps"]
    write_markdown_files(data)


if __name__ == "__main__":
    main()
