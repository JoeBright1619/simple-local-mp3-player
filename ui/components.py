import tkinter as tk
from tkinter import ttk

def build_components(root, app):
    # TIME FRAME
    time_frame = ttk.Frame(root)
    time_frame.pack(pady=10)

    current_time_label = ttk.Label(time_frame, text="00:00")
    current_time_label.pack(side=tk.LEFT)

    progress_bar = ttk.Progressbar(
        time_frame, orient=tk.HORIZONTAL, length=200, mode='determinate'
    )
    progress_bar.pack(side=tk.LEFT, padx=10)

    total_time_label = ttk.Label(time_frame, text="00:00")
    total_time_label.pack(side=tk.LEFT)

    # SONG LABEL
    song_label = tk.Label(root, text="No song loaded", font=("Arial", 12), wraplength=350)
    song_label.pack(pady=10)

    # BUTTONS
    frame = tk.Frame(root)
    frame.pack(pady=10)

    tk.Button(frame, text="Load Music", width=12, command=app.load_music).grid(row=0, column=0, padx=5, pady=5)
    tk.Button(frame, text="Shuffle", width=12, command=app.reshuffle).grid(row=0, column=1, padx=5, pady=5)

    tk.Button(frame, text="Previous", width=12, command=app.previous).grid(row=1, column=0, padx=5, pady=5)

    play_button = tk.Button(frame, text="Play", width=12, command=app.pause_unpause)
    play_button.grid(row=1, column=1, padx=5, pady=5)

    tk.Button(frame, text="Next", width=12, command=app.next).grid(row=1, column=2, padx=5, pady=5)
    tk.Button(frame, text="Stop", width=12, command=app.stop).grid(row=2, column=0, columnspan=3, pady=5)
    tk.Button(frame, text="Restart Playlist", width=12, command=app.restart_playlist).grid(row=0, column=2, columnspan=2, pady=5)

    return (
        song_label,
        current_time_label,
        total_time_label,
        progress_bar,
        play_button
    )
