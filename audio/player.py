import pygame
from mutagen.mp3 import MP3

class MusicPlayer:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.set_endevent(pygame.USEREVENT)
        self.current_song_length = 0
        
    def load(self, filepath):
        pygame.mixer.music.load(filepath)
        audio = MP3(filepath)
        self.current_song_length = audio.info.length

    def play(self):
        pygame.mixer.music.play()

    def pause(self):
        pygame.mixer.music.pause()

    def unpause(self):
        pygame.mixer.music.unpause()

    def stop(self):
        pygame.mixer.music.stop()

    def is_busy(self):
        return pygame.mixer.music.get_busy()

    def get_pos(self):
        return pygame.mixer.music.get_pos() / 1000  # seconds

    def get_song_length(self):
        return self.current_song_length