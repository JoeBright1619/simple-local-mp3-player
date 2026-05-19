import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk  # for button icons
from .helpers import resource_path

def build_components(root, app):
    # --- Styles ---
    style = ttk.Style()
    style.theme_use("clam")  # clean modern theme

    style.configure("TButton",
                    font=("Arial", 10, "bold"),
                    foreground="#ffffff",
                    background="#555555",
                    padding=5)
    style.map("TButton",
              background=[('active', '#777777')])

    style.configure("TScale",
                    troughcolor="#ddd",
                    background="#148D1C")

    style.configure("TProgressbar",
                    troughcolor="#ddd",
                    background="#148D1C",
                    thickness=12)

    style.configure("Song.TLabel",
                    font=("Arial", 12, "bold"),
                    foreground="#333333")

    style.configure("Time.TLabel",
                    font=("Arial", 10),
                    foreground="#555555")

    # --- Time / Progress Frame ---
    time_frame = ttk.Frame(root)
    time_frame.pack(pady=10)

    current_time_label = ttk.Label(time_frame, text="00:00", style="Time.TLabel")
    current_time_label.pack(side=tk.LEFT)

    progress_bar = ttk.Scale(
        time_frame, from_=0, to=100, orient=tk.HORIZONTAL, length=220, style="TScale"
    )
    progress_bar.pack(side=tk.LEFT, padx=10)
    
    # Bind seeking event
    progress_bar.bind("<ButtonRelease-1>", lambda e: app.seek_music(progress_bar.get()))

    total_time_label = ttk.Label(time_frame, text="00:00", style="Time.TLabel")
    total_time_label.pack(side=tk.LEFT)

    # --- Song Label ---
    song_label = ttk.Label(root, text="No song loaded", style="Song.TLabel", wraplength=350)
    song_label.pack(pady=10)

    # --- Buttons Frame ---
    frame = ttk.Frame(root)
    frame.pack(pady=10)

    # Optional: Load icons for play/pause, next, previous
    def load_icon(path, size=(30, 30)):
        img = Image.open(resource_path(path))
        img = img.resize(size, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)

    # Replace these paths with your actual icon file paths
    play_icon = load_icon("icons/play.png")
    pause_icon = load_icon("icons/pause.png")
    next_icon = load_icon("icons/next.png")
    prev_icon = load_icon("icons/prev.png")
    stop_icon = load_icon("icons/stop.png")
    restart_icon = load_icon("icons/restart.png")
    shuffle_icon = load_icon("icons/shuffle.png")
    load_icon_img = load_icon("icons/folder.png")

    # Row 0: Load & Shuffle
    ttk.Button(frame, text="Load", image=load_icon_img, compound="left", command=app.load_music, takefocus=0).grid(row=0, column=0, padx=5, pady=5)
    ttk.Button(frame, text="Shuffle", image=shuffle_icon, compound="left", command=app.reshuffle, takefocus=0).grid(row=0, column=1, padx=5, pady=5)
    ttk.Button(frame, text="Restart", image=restart_icon, compound="left", command=app.restart_playlist, takefocus=0).grid(row=0, column=2, padx=5, pady=5)

    # Row 1: Previous, Play/Pause, Next
    prev_button = ttk.Button(frame, image=prev_icon, command=app.previous, takefocus=0)
    prev_button.grid(row=1, column=0, padx=5, pady=5)

    play_button = ttk.Button(frame, image=play_icon, command=app.pause_unpause, takefocus=0)
    play_button.grid(row=1, column=1, padx=5, pady=5)

    next_button = ttk.Button(frame, image=next_icon, command=app.next, takefocus=0)
    next_button.grid(row=1, column=2, padx=5, pady=5)

    # Row 2: Stop button
    ttk.Button(frame, image=stop_icon, command=app.stop, takefocus=0).grid(row=2, column=0, columnspan=3, pady=5)

    # Keep references to images so they don't get garbage collected
    button_icons = {
        "play": play_icon, "pause": pause_icon,
        "next": next_icon, "prev": prev_icon,
        "stop": stop_icon, "restart": restart_icon,
        "shuffle": shuffle_icon, "load": load_icon_img
    }

    return (
        song_label,
        current_time_label,
        total_time_label,
        progress_bar,
        play_button,
        button_icons  # keep icon refs
    )
