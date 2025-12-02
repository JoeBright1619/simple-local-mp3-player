import os
import random
import pygame
import tkinter as tk
from tkinter import ttk, filedialog
from mutagen.mp3 import MP3

# Initialize Pygame Mixer
pygame.init()
pygame.mixer.init()
pygame.mixer.music.set_endevent(pygame.USEREVENT)

# Global variables
playlist = []
current_index = 0
is_playing = False
is_stopped = True
current_song_length = 0
progress_updater = None

# Function to load music folder
def load_music():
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

# Function to play music
def play_music():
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


def format_time(seconds):
    minutes = int(seconds // 60)
    seconds = int(seconds % 60)
    return f"{minutes:02d}:{seconds:02d}"


def update_time_display():
    global progress_updater
    if pygame.mixer.music.get_busy():
        # Get current position in seconds
        current_time = pygame.mixer.music.get_pos() / 1000

        # Update labels
        current_time_label.config(text=format_time(current_time))
        total_time_label.config(text=format_time(current_song_length))

        # Update progress bar
        progress = (current_time / current_song_length) * 100
        progress_bar['value'] = progress

    # Update every second
    progress_updater = root.after(1000, update_time_display)


# Function to toggle play/pause
def toggle_play():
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

# Function to play next song
def next_song():
    global current_index
    if playlist:
        current_index = (current_index + 1) % len(playlist)
        play_music()
    play_button.config(text="Pause")

# Function to play previous song
def previous_song():
    global current_index
    if playlist:
        current_index = (current_index - 1) % len(playlist)
        play_music()
    play_button.config(text="Pause")

# Function to reshuffle playlist
def reshuffle():
    global current_index
    if playlist:
        shuffle_playlist(current_index)
        # Do not restart current song; just update playlist

# Function to stop music
def stop_music():
    global is_playing, current_index, is_stopped, progress_updater
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.stop()
        is_playing = False
        is_stopped = True
    current_index = 0
    if progress_updater:
        root.after_cancel(progress_updater)
    update_song_label()
    play_button.config(text="Play")
    current_time_label.config(text="00:00")
    progress_bar['value'] = 0

# Update song label
def update_song_label():
    if playlist:
        song_label.config(text=os.path.basename(playlist[current_index]))
    else:
        song_label.config(text="No song loaded")

# Check for song end
def check_music_end():
    if pygame.mixer.music.get_busy():  # Only check events when music is active
        for event in pygame.event.get():
            if event.type == pygame.USEREVENT:
                next_song()
    root.after(100, check_music_end)

# Create GUI
root = tk.Tk()
root.title("Simple MP3 Player")
root.geometry("400x400")

# Add time display and progress bar
time_frame = ttk.Frame(root)
time_frame.pack(pady=10)

current_time_label = ttk.Label(time_frame, text="00:00")
current_time_label.pack(side=tk.LEFT)

progress_bar = ttk.Progressbar(time_frame, orient=tk.HORIZONTAL, length=200, mode='determinate')
progress_bar.pack(side=tk.LEFT, padx=10)

total_time_label = ttk.Label(time_frame, text="00:00")
total_time_label.pack(side=tk.LEFT)

# Song label
song_label = tk.Label(root, text="No song loaded", font=("Arial", 12), wraplength=350)
song_label.pack(pady=10)

# Buttons frame
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

# Load and Shuffle buttons
load_button = tk.Button(button_frame, text="Load Music", command=load_music, width=12)
load_button.grid(row=0, column=0, padx=5, pady=5)

shuffle_button = tk.Button(button_frame, text="Shuffle", command=reshuffle, width=12)
shuffle_button.grid(row=0, column=1, padx=5, pady=5)

# Previous, Play/Pause, Next buttons
previous_button = tk.Button(button_frame, text="Previous", command=previous_song, width=12)
previous_button.grid(row=1, column=0, padx=5, pady=5)

play_button = tk.Button(button_frame, text="Play", command=toggle_play, width=12)
play_button.grid(row=1, column=1, padx=5, pady=5)

next_button = tk.Button(button_frame, text="Next", command=next_song, width=12)
next_button.grid(row=1, column=2, padx=5, pady=5)

# Stop button
stop_button = tk.Button(button_frame, text="Stop", command=stop_music, width=12)
stop_button.grid(row=2, column=0, columnspan=3, pady=5)  # Span all columns

# Start checking for song end events
root.after(100, check_music_end)

# Run the application
root.mainloop()