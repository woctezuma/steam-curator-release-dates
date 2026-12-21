> [!WARNING]
> The API endpoint [`/broadcast/ajaxgetbatchappcapsuleinfo`][api-endpoint] was deactivated on May 4, 2023 and now returns HTTP 404. The script can no longer fetch release dates: running `python query_curator_apps.py --force-update` logs an error and exports empty data. Only previously generated JSON and Markdown files remain usable.

# Steam Curator's Release Dates

This repository contains Python code to query Steam API to display hidden release dates for a Curator list.

![Illustration cover][img-cover]

## Requirements

- Install the latest version of [Python 3.X][python-download-url].
- Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python query_curator_apps.py
```

<!-- Definitions -->

[img-cover]: <https://github.com/woctezuma/steam-curator-release-dates/wiki/img/cover.png>
[python-download-url]: <https://www.python.org/downloads/>
[api-endpoint]: <https://github.com/Revadike/InternalSteamWebAPI/wiki/Get-Batch-App-Capsule>
