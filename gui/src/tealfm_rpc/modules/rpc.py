import datetime
import traceback

import requests
from PySide6.QtCore import QObject, QTimer, Signal
from atproto_client import Client as ATPClient
from atproto_client.exceptions import BadRequestError
from pypresence import Presence, ActivityType, PipeClosed

headers = {
    "user-agent": "tealfm-rpc",
}


def get_playing_track(did: str, atp_client: ATPClient) -> dict:
    try:
        status_record = atp_client.com.atproto.repo.get_record(
            {
                "repo": did,
                "collection": "fm.teal.actor.status",
                "rkey": "self",
            }
        )
    except BadRequestError as e:
        if "Could not locate record" in str(e):
            return {}

        raise e

    result = dict(status_record.value)

    expiry = result.get(
        "expiry", datetime.datetime.fromtimestamp(0, datetime.timezone.utc).isoformat()
    )
    parsed_expiry = datetime.datetime.fromisoformat(expiry)
    if parsed_expiry < datetime.datetime.now(datetime.timezone.utc):
        return {}

    item = dict(result.get("item", {}))
    return item


def get_album_art_url_deezer(query: str) -> str:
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


def check_cover_art_archive(mbid: str) -> bool:
    resp = requests.get(
        f"https://coverartarchive.org/release/{mbid}/front-1200", headers=headers
    )
    try:
        resp.raise_for_status()
    except:
        return False

    return True


class RPCWorker(QObject):
    did: str
    atp_client: ATPClient
    error = Signal(str)
    rpc: Presence

    def __init__(self, interval: int, did: str, atp_client: ATPClient, parent=None):
        super().__init__(parent)

        self.did = did
        self.atp_client = atp_client

        self.timer = QTimer()
        self.timer.setInterval(1000 * interval)
        self.timer.timeout.connect(self.safe_update_rpc)
        self.timer.start()

    def safe_update_rpc(self):
        try:
            self.update_rpc()
        except PipeClosed:
            try:
                self.rpc.connect()
            except:
                self.error.emit(
                    "Connection to Discord client lost. Make sure Discord is running."
                )
        except:
            self.error.emit(traceback.format_exc())

    def update_rpc(self):
        track_dict = get_playing_track(self.did, self.atp_client)
        if not track_dict:
            self.rpc.clear()
            return

        track = track_dict.get("trackName", "")
        if not track:
            self.rpc.clear()
            return

        album = track_dict.get("releaseName", "")
        artists = track_dict.get("artists", [])
        main_artist = ""
        if artists:
            main_artist = dict(artists[0]).get("artistName", "")

        mbid = track_dict.get("releaseMbId", "").removeprefix("mbid:")
        album_art_url = ""
        if mbid and check_cover_art_archive(mbid):
            album_art_url = f"https://coverartarchive.org/release/{mbid}/front-1200"
        else:
            search_query = ""
            if not main_artist and album:
                search_query = album
            elif main_artist and album:
                search_query = f"{album} - {main_artist}"

            if search_query:
                try:
                    album_art_url = get_album_art_url_deezer(search_query)
                except:
                    # This is not essential, so we won't throw the user an error
                    # if we can't get the art
                    print(traceback.format_exc())

        if album_art_url:
            self.rpc.update(
                activity_type=ActivityType.LISTENING,
                name=main_artist if main_artist else "Unknown Artist",
                details=track if track else "Unknown Track",
                state=main_artist if main_artist else "Unknown Artist",
                large_image=album_art_url,
                large_text=album if album else "Unknown Album",
                buttons=[
                    {
                        "label": "teal.fm Profile",
                        "url": f"https://teal.fm/profile/{self.did}",
                    }
                ],
            )
        else:
            self.rpc.update(
                activity_type=ActivityType.LISTENING,
                name=main_artist if main_artist else "Unknown Artist",
                details=track if track else "Unknown Track",
                state=main_artist if main_artist else "Unknown Artist",
                large_text=album if album else "Unknown Album",
                buttons=[
                    {
                        "label": "teal.fm Profile",
                        "url": f"https://teal.fm/profile/{self.did}",
                    }
                ],
            )
