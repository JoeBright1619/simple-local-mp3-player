import os
import random

class Playlist:
    def __init__(self):
        self.songs = []
        self.current = 0

    def load_folder(self, folder):
        self.songs = [
            os.path.join(folder, f)
            for f in os.listdir(folder)
            if f.endswith(".mp3")
        ]
        random.shuffle(self.songs)
        self.current = 0

    def shuffle_after_current(self):
        after = self.songs[self.current + 1:]
        random.shuffle(after)
        self.songs = self.songs[:self.current + 1] + after

    def next(self):
        if self.songs:
            self.current = (self.current + 1) % len(self.songs)
            return self.songs[self.current]

    def previous(self):
        if self.songs:
            self.current = (self.current - 1) % len(self.songs)
            return self.songs[self.current]

    def current_song(self):
        if self.songs:
            return self.songs[self.current]
        return None
