class Playlist:
    def __init__(self):
        self.songs = []
        self.current = 0
    
    # Function to load music folder
    def load_music(self):
        global playlist, current_index
        folder = filedialog.askdirectory(title="Select Music Folder")
        if folder:
            playlist = [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".mp3")]
            random.shuffle(playlist)
            current_index = 0
            play_music()
            toggle_play()

    # Function to shuffle playlist properly
    def shuffle_playlist(current):
        global playlist
        # Shuffle the remaining songs after the current one
        second_playlist = playlist[current+1:]
        random.shuffle(second_playlist)
        playlist = playlist[:current+1] + second_playlist

    # Function to reshuffle playlist
    def reshuffle():
        global current_index
        if playlist:
            shuffle_playlist(current_index)
            # Do not restart current song; just update playlist
