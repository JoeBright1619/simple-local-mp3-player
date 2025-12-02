import tkinter as tk
from tkinter import ttk, filedialog

from audio.player import MusicPlayer
from audio.playlist import Playlist
from audio.time_utils import format_time

from ui.events import start_event_listener
from ui.components import build_components


class MusicApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple MP3 Player")
        self.root.geometry("400x400")

        # Core logic
        self.player = MusicPlayer()
        self.playlist = Playlist()

        # GUI components
        (
            self.song_label,
            self.current_time_label,
            self.total_time_label,
            self.progress_bar,
            self.play_button,
        ) = build_components(root, self)

        # Start event loop
        start_event_listener(root, self)

    # === ACTIONS ===

    def load_music(self):
        folder = filedialog.askdirectory(title="Select Music Folder")
        if not folder:
            return

        self.playlist.load_folder(folder)
        self.play()
        self.play_button.config(text="Pause")

    def play(self):
        song = self.playlist.current_song()
        if not song:
            return

        self.player.load(song)
        self.player.play()
        self.update_song_label()
        self.update_time_display()

    def pause_unpause(self):
        if self.player.is_busy():
            self.player.pause()
            self.play_button.config(text="Play")
        else:
            self.player.unpause()
            self.play_button.config(text="Pause")

    def next(self):
        self.playlist.next()
        self.play()

    def previous(self):
        self.playlist.previous()
        self.play()

    def reshuffle(self):
        self.playlist.shuffle_after_current()

    def stop(self):
        self.player.stop()
        self.play_button.config(text="Play")
        self.progress_bar['value'] = 0
        self.current_time_label.config(text="00:00")

    # === DISPLAY ===

    def update_song_label(self):
        song = self.playlist.current_song()
        if song:
            from os.path import basename
            self.song_label.config(text=basename(song))
        else:
            self.song_label.config(text="No song loaded")

    def update_time_display(self):
        if self.player.is_busy():
            current = self.player.get_pos()
            length = self.player.get_song_length()

            self.current_time_label.config(text=format_time(current))
            self.total_time_label.config(text=format_time(length))

            # Progress bar
            if length > 0:
                self.progress_bar['value'] = (current / length) * 100

        self.root.after(1000, self.update_time_display)
