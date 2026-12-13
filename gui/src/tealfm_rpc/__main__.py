# Nuitka options. These determine compilation settings based on the current OS.
# nuitka-project-if: {OS} == "Darwin":
#    nuitka-project: --standalone
#    nuitka-project: --macos-create-app-bundle
#    nuitka-project: --macos-app-mode=ui-element
#    nuitka-project: --macos-app-icon={MAIN_DIRECTORY}/assets/icon.png
#    nuitka-project: --macos-app-version=1.0.0
# nuitka-project-if: {OS} == "Windows":
#    nuitka-project: --windows-icon-from-ico={MAIN_DIRECTORY}/assets/icon.png
#    nuitka-project: --windows-console-mode=disable
# nuitka-project-if: {OS} in ("Linux", "FreeBSD", "OpenBSD"):
#    nuitka-project: --onefile

# These are standard options that are needed on all platforms.
# nuitka-project: --include-data-file={MAIN_DIRECTORY}/assets/*.png=assets/
# nuitka-project: --product-version=1.0.0
# nuitka-project: --copyright="© 2026 Harry Walker. All rights reserved."
# nuitka-project: --plugin-enable=pyside6
# nuitka-project: --include-package=atproto_client
# nuitka-project: --include-package=atproto_identity

from PySide6.QtCore import QThread
from atproto import Client as ATPClient, IdResolver
from PySide6.QtGui import QIcon, QAction, QGuiApplication, Qt, QDesktopServices
from PySide6.QtWidgets import (
    QApplication,
    QSystemTrayIcon,
    QMenu,
    QMainWindow,
    QMessageBox,
)
from pypresence import Presence

from tealfm_rpc.modules.helpers import get_latest_version
from tealfm_rpc.modules.rpc import RPCWorker
from tealfm_rpc.ui.settings_window import Ui_MainWindow
from tealfm_rpc.modules import config
import pathlib
import platform
import traceback
import sys

file_path = pathlib.Path(__file__).parent
if "__compiled__" in globals():
    # Path to assets directory is slightly different in Nuitka builds
    file_path = file_path.parent

# Create ATProto client
atp_client = ATPClient()
did_resolver = IdResolver()

# Init globals
did = ""
handle = ""
interval = -1

version = "1.0.1"


class MainWindow(QMainWindow):
    rpc_thread: QThread | None = None
    rpc_worker: RPCWorker | None = None

    def __init__(self):
        super(MainWindow, self).__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowIcon(
            QIcon(file_path.joinpath("assets/icon.png").resolve().as_posix())
        )

        if (
            "Nightly" not in version
            and "RC" not in version
            and not pathlib.Path("/.flatpak-info").exists()
        ):
            self.check_for_updates()

        self.ui.saveButton.clicked.connect(self.update_settings)

    def check_for_updates(self):
        try:
            latest_version = get_latest_version()
        except:
            QMessageBox.warning(
                self,
                "Failed to check for updates",
                f"""Failed to check for updates:

{traceback.format_exc()}""",
            )
            return

        latest_version_split = latest_version.split(".")
        current_version_split = version.split(".")

        to_update = False

        for place in range(len(latest_version_split)):
            if latest_version_split[place] > current_version_split[place]:
                to_update = True
                break
            elif latest_version_split[place] < current_version_split[place]:
                break

        if to_update:
            update = QMessageBox.question(
                self,
                "Update available",
                f"""An update to teal.rpc is available. Would you like to update?

Your version: {version}
Latest version: {latest_version}""",
            )
            if update == QMessageBox.StandardButton.Yes:
                QDesktopServices.openUrl(
                    "https://github.com/hwalker56/tealfm-rpc/releases/latest"
                )
                sys.exit()

    def update_settings(self):
        global did, handle, interval
        handle_input = self.ui.handleEntry.text()
        did_input = did_resolver.handle.resolve(handle_input)
        if not did_input:
            QMessageBox.warning(
                self,
                "Invalid handle",
                "Could not resolve handle! Please ensure you typed it correctly.",
            )
            return

        did = did_input
        handle = handle_input
        interval = self.ui.intervalEntry.value()

        config.save_config(
            {
                "did": did,
                "handle": handle,
                "interval": interval,
            }
        )

        if self.rpc_thread and self.rpc_worker:
            self.stop_rpc()

        self.start_rpc()

        self.hide()

    def load_settings(self):
        global handle, interval
        self.ui.handleEntry.setText(handle)
        self.ui.intervalEntry.setValue(interval)

        self.start_rpc()

    def start_rpc(self):
        global did, atp_client, interval
        self.rpc_thread = QThread()
        self.rpc_worker = RPCWorker(interval, did, atp_client)

        try:
            rpc = Presence("1579285780591935648")
            rpc.connect()
        except:
            QMessageBox.critical(
                self,
                "Failed to connect to Discord client",
                f"""teal.rpc failed to connect to your Discord client. Make sure Discord is running.

{traceback.format_exc()}""",
            )
            sys.exit(1)

        self.rpc_worker.rpc = rpc

        self.rpc_worker.moveToThread(self.rpc_thread)
        self.rpc_worker.error.connect(self.handle_error)
        self.rpc_thread.started.connect(self.rpc_worker.safe_update_rpc)

        self.rpc_thread.start()

    def stop_rpc(self):
        thread = self.rpc_thread
        worker = self.rpc_worker

        self.rpc_thread = None
        self.rpc_worker = None

        worker.timer.stop()
        thread.quit()
        thread.wait()

    def handle_error(self, error: str):
        QMessageBox.warning(
            self,
            "Failed to set status",
            f"""teal.rpc encountered an exception while updating your status.

{error}""",
        )


class TrayIcon(QSystemTrayIcon):
    def __init__(self, parent=None):
        super().__init__(parent)
        tray_icon = QIcon(file_path.joinpath("assets/tray.png").resolve().as_posix())
        if platform.system() == "Darwin":
            tray_icon.setIsMask(True)
        else:
            theme = QGuiApplication.styleHints().colorScheme()
            if theme == Qt.ColorScheme.Dark:
                tray_icon = QIcon(file_path.joinpath("assets/tray-dark.png").as_posix())

        self.setIcon(tray_icon)
        self.setVisible(True)

    def update_icon(self):
        if platform.system() == "Darwin":
            return

        theme = QGuiApplication.styleHints().colorScheme()
        tray_icon = QIcon(file_path.joinpath("assets/tray.png").resolve().as_posix())
        if theme == Qt.ColorScheme.Dark:
            tray_icon = QIcon(file_path.joinpath("assets/tray-dark.png").as_posix())

        self.setIcon(tray_icon)


def main():
    global did, handle, interval
    app = QApplication()
    app.setQuitOnLastWindowClosed(False)

    tray = TrayIcon()

    QGuiApplication.styleHints().colorSchemeChanged.connect(tray.update_icon)

    window = MainWindow()
    menu = QMenu()

    action = QAction("Settings")
    action.triggered.connect(window.show)
    action.triggered.connect(window.raise_)
    action.triggered.connect(window.activateWindow)
    menu.addAction(action)

    quit_action = QAction("Quit")
    quit_action.triggered.connect(window.stop_rpc)
    quit_action.triggered.connect(app.quit)
    menu.addAction(quit_action)

    tray.setContextMenu(menu)

    try:
        settings = config.read_config()
    except:
        # If we can't read config (first run, invalid JSON, etc), show the settings window.
        window.show()
    else:
        try:
            did = settings["did"]
            handle = settings["handle"]
            interval = settings["interval"]
        except KeyError:
            window.show()
        else:
            if not did_resolver.did.resolve(did) or interval < 15:
                QMessageBox.information(
                    window,
                    "Invalid settings detected!",
                    "Some of your saved settings are invalid.",
                )
                window.show()
            else:
                window.load_settings()

    app.exec()


if __name__ == "__main__":
    main()
