import os
os.environ.setdefault('SDL_AUDIODRIVER', 'directsound')

import pygame
from mutagen import File as MutagenFile

class MusicPlayer:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.set_endevent(pygame.USEREVENT)
        self.current_song_length = 0
        self.seek_offset = 0
        
    def load(self, filepath):
        pygame.mixer.music.load(filepath)
        audio = MutagenFile(filepath)
        self.current_song_length = audio.info.length if audio and audio.info else 0

    def play(self, start_pos=0):
        pygame.mixer.music.play(start=start_pos)
        self.seek_offset = start_pos

    def seek(self, pos):
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.play(start=pos)
            self.seek_offset = pos

    def pause(self):
        pygame.mixer.music.pause()

    def unpause(self):
        pygame.mixer.music.unpause()

    def stop(self):
        pygame.mixer.music.stop()

    def is_busy(self):
        return pygame.mixer.music.get_busy()

    def get_pos(self):
        # pygame.mixer.music.get_pos() returns time since play() was called in ms
        return (pygame.mixer.music.get_pos() / 1000) + self.seek_offset

    def get_song_length(self):
        return self.current_song_length