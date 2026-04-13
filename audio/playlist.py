import os
import random
from audio import history 

class Playlist:
    def __init__(self):
        self.songs = []
        self.current = 0

    def load_folder(self, folder):
        self.current_folder = folder
        folder_info = history.get_folder_info(folder)

        # Get supported audio files
        supported_exts = (".mp3", ".m4a")
        scanned_songs = [
            os.path.join(folder, f)
            for f in os.listdir(folder)
            if f.lower().endswith(supported_exts)
        ]

        # Determine playlist order
        if folder_info:
            # Resume previous order while syncing with current folder contents.
            previous_order = folder_info.get("playlist_order", [])
            scanned_set = set(scanned_songs)

            # Keep only songs that still exist in folder.
            ordered_existing = [song for song in previous_order if song in scanned_set]

            # Add newly discovered songs not present in history.
            known_set = set(ordered_existing)
            new_songs = [song for song in scanned_songs if song not in known_set]

            self.songs = ordered_existing + new_songs
            self.current = min(folder_info.get("last_index", 0), max(len(self.songs) - 1, 0))
        else:
            # First time folder
            self.songs = scanned_songs
            random.shuffle(self.songs)
            self.current = 0

        # Save history immediately
        history.update_folder_info(self.current_folder, self.songs, self.current)

    def shuffle_after_current(self):
        after = self.songs[self.current + 1:]
        random.shuffle(after)
        self.songs = self.songs[:self.current + 1] + after
        history.update_folder_info(self.current_folder, self.songs, self.current)
    def shuffle_and_restart(self):
        
        random.shuffle(self.songs)
        history.update_folder_info(self.current_folder, self.songs, self.current)
        self.restart()
    def next(self):
        if self.songs:
            self.current = (self.current + 1) % len(self.songs)
            history.update_folder_info(self.current_folder, self.songs, self.current)
            return self.songs[self.current]

    def previous(self):
        if self.songs:
            self.current = (self.current - 1) % len(self.songs)
            history.update_folder_info(self.current_folder, self.songs, self.current)
            return self.songs[self.current]

    def current_song(self):
        if self.songs:
            return self.songs[self.current]
        return None
    
    def restart(self):
        self.current = 0
        history.update_folder_info(self.current_folder, self.songs, self.current)
