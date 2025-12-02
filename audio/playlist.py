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

        # Get all mp3 files
        self.songs = [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".mp3")]

        # Determine playlist order
        if folder_info:
                # Resume previous order and index
            self.songs = folder_info["playlist_order"]
            self.current = folder_info["last_index"]
        else:
            # First time folder
            random.shuffle(self.songs)
            self.current = 0

        # Save history immediately
        history.update_folder_info(self.current_folder, self.songs, self.current)

    def shuffle_after_current(self):
        after = self.songs[self.current + 1:]
        random.shuffle(after)
        self.songs = self.songs[:self.current + 1] + after
        history.update_folder_info(self.current_folder, self.songs, self.current)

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
