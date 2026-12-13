import requests


def get_latest_version() -> str:
    """Gets the tag of the latest stable release from the GitHub API

    Returns:
        The latest tag from the GitHub API"""
    api_url = "https://api.github.com/repos/hwalker56/tealfm-rpc/releases/latest"

    api_response_raw = requests.get(api_url)
    api_response_raw.raise_for_status()
    api_response = api_response_raw.json()

    latest_version = api_response["tag_name"].replace("v", "")

    return latest_version
