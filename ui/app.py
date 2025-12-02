from ..audio.player import MusicPlayer
from ..audio.playlist import Playlist

class MusicApp:
    def __init__(self, root):
        self.root = root
        self.player = MusicPlayer()
        self.playlist = Playlist()
        self.build_ui()
        self.start_event_listener()
