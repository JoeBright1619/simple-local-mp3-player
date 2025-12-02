import pygame

class MusicPlayer:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.set_endevent(pygame.USEREVENT)
        
    # Function to play music
    def play_music(self, filepath):
        global is_playing, current_song_length
        if playlist:
            pygame.mixer.music.load(playlist[current_index])
            pygame.mixer.music.play()
            is_playing = True
            play_button.config(text="Pause")
            update_song_label()

            # Get song length using Mutagen
            audio = MP3(playlist[current_index])
            current_song_length = audio.info.length
            update_time_display()  # Start updating time display

        # Function to play next song
    def next_song(self):
        global current_index
        if playlist:
            current_index = (current_index + 1) % len(playlist)
            play_music()
        play_button.config(text="Pause")

    # Function to play previous song
    def previous_song(self):
        global current_index
        if playlist:
            current_index = (current_index - 1) % len(playlist)
            play_music()
        play_button.config(text="Pause")

    # Function to toggle play/pause
    def toggle_play(self):
        global is_playing, is_stopped
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.pause()
            is_playing = False
            play_button.config(text="Play")
        else:
            if is_stopped:
                play_music()
                is_stopped = False
            else:
                pygame.mixer.music.unpause()
            is_playing = True
            play_button.config(text="Pause")

    