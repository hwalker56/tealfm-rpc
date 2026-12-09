import datetime
import traceback

import requests
from PySide6.QtCore import QObject, QTimer
from atproto_client import Client as ATPClient
from pypresence import Presence, ActivityType

headers = {
    "user-agent": "tealfm-rpc",
}


def get_playing_track(did: str, atp_client: ATPClient) -> dict:
    status_record = atp_client.com.atproto.repo.get_record(
        {
            "repo": did,
            "collection": "fm.teal.actor.status",
            "rkey": "self",
        }
    )

    result = dict(status_record.value)

    expiry = result.get(
        "expiry", datetime.datetime.fromtimestamp(0, datetime.timezone.utc).isoformat()
    )
    parsed_expiry = datetime.datetime.fromisoformat(expiry)
    if parsed_expiry < datetime.datetime.now(datetime.timezone.utc):
        return {}

    item = dict(result.get("item", {}))
    return item


def get_album_art_url(query: str) -> str:
    resp = requests.get(
        f"https://api.deezer.com/search/album?q={query}", headers=headers
    )
    resp.raise_for_status()

    resp_dict = resp.json()
    data = resp_dict.get("data", [])
    if len(data) == 0:
        return ""

    top_result = dict(data[0])

    return top_result.get("cover_xl", "")


class RPCWorker(QObject):
    did: str
    atp_client: ATPClient

    def __init__(self, interval: int, did: str, atp_client: ATPClient, parent=None):
        super().__init__(parent)

        # Create Discord RPC client
        self.RPC = Presence("1579285780591935648")
        self.RPC.connect()

        self.did = did
        self.atp_client = atp_client

        self.timer = QTimer()
        self.timer.setInterval(1000 * interval)
        self.timer.timeout.connect(self.update_rpc)
        self.timer.start()

    def update_rpc(self):
        track_dict = get_playing_track(self.did, self.atp_client)
        if not track_dict:
            self.RPC.clear()
            return

        track = track_dict.get("trackName", "")
        if not track:
            self.RPC.clear()
            return

        album = track_dict.get("releaseName", "")
        artists = track_dict.get("artists", [])

        search_query = ""
        main_artist = ""
        if not artists and album:
            search_query = album
        elif artists and album:
            main_artist = dict(artists[0]).get("artistName", "")
            if main_artist:
                search_query = f"{album} - {main_artist}"
            else:
                search_query = album

        album_art_url = ""
        if search_query:
            try:
                album_art_url = get_album_art_url(search_query)
            except:
                print(traceback.format_exc())

        self.RPC.update(
            activity_type=ActivityType.LISTENING,
            name=main_artist if main_artist else "Unknown Artist",
            details=track if track else "Unknown Track",
            state=main_artist if main_artist else "Unknown Artist",
            large_image=album_art_url,
            large_text=album if album else "Unknown Album",
            small_image="circle-play",
            small_text="Playing",
        )
