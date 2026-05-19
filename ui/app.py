import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from audio.player import MusicPlayer
from audio.playlist import Playlist
from audio.time_utils import format_time

from ui.events import start_event_listener
from ui.components import build_components


class MusicApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple MP3 Player")
        self.root.geometry("500x500")

        # Core logic
        self.player = MusicPlayer()
        self.playlist = Playlist()

        # GUI components
        (
            self.song_label,
            self.current_time_label,
            self.total_time_label,
            self.progress_bar,
            self.play_button,
            self.button_icons
        ) = build_components(root, self)
        
        # Bind Spacebar to pause/unpause
        self.root.bind("<space>", lambda e: self.pause_unpause())

         # Playlist window state
        self.playlist_window = None

        # Small link-like button to open/close playlist view
        self.playlist_link = tk.Label(self.root, text="See playlist", fg="blue", cursor="hand2")
        self.playlist_link.bind("<Button-1>", lambda e: self.toggle_playlist_view())
        # Place it in the top-right corner; adjust as needed for your layout
        self.playlist_link.place(x=380, y=8)
        
        # Start event loop
        start_event_listener(root, self)

    # === ACTIONS ===

    def load_music(self):
        folder = filedialog.askdirectory(title="Select Music Folder")
        if not folder:
            return

        folder_info = None
        try:
            from audio import history
            folder_info = history.get_folder_info(folder)
        except:
            pass

        self.playlist.load_folder(folder)

        # If folder was played recently and not at the end, ask user
        if folder_info:
            last_index = folder_info["last_index"]
            if last_index < len(self.playlist.songs) - 1 and history.was_recently_played(folder):
                answer = messagebox.askyesno("Reshuffle Playlist?",
                                            "This folder was recently played. Do you want to reshuffle and restart the playlist?")
                if answer:
                    self.playlist.shuffle_and_restart()

        self.play()
        self.play_button.config(text="Pause")
        
    def play(self):
        song = self.playlist.current_song()
        if not song:
            return

        self.player.load(song)
        self.player.play()
        self.update_song_label()
        self.update_time_display()

    def pause_unpause(self):
        if self.player.is_busy():
            self.player.pause()
            self.play_button.config(text="Play")
        else:
            self.player.unpause()
            self.play_button.config(text="Pause")

    def next(self):
        self.playlist.next()
        self.play()

    def previous(self):
        self.playlist.previous()
        self.play()

    def reshuffle(self):
        self.playlist.shuffle_after_current()

    def stop(self):
        self.player.stop()
        self.play_button.config(text="Play")
        self.progress_bar['value'] = 0
        self.current_time_label.config(text="00:00")
    
    def restart_playlist(self):
        self.playlist.restart()
        self.play()
        self.play_button.config(text="Pause")

    def seek_music(self, value):
        length = self.player.get_song_length()
        if length > 0:
            target_time = (float(value) / 100) * length
            self.player.seek(target_time)

     # Playlist view methods
    def toggle_playlist_view(self):
        if self.playlist_window and tk.Toplevel.winfo_exists(self.playlist_window):
            self._close_playlist_window()
        else:
            self._open_playlist_window()

    def _open_playlist_window(self):
        # Create small Toplevel showing songs
        self.playlist_window = tk.Toplevel(self.root)
        self.playlist_window.title("Playlist")
        self.playlist_window.geometry("320x300")
        self.playlist_window.transient(self.root)
        self.playlist_window.grab_set()

        # Close handler
        self.playlist_window.protocol("WM_DELETE_WINDOW", self._close_playlist_window)

        # Listbox + scrollbar
        frame = ttk.Frame(self.playlist_window)
        frame.pack(fill="both", expand=True, padx=8, pady=8)

        scrollbar = ttk.Scrollbar(frame, orient="vertical")
        listbox = tk.Listbox(frame, yscrollcommand=scrollbar.set, selectmode="browse")
        scrollbar.config(command=listbox.yview)
        scrollbar.pack(side="right", fill="y")
        listbox.pack(side="left", fill="both", expand=True)

        # Populate list
        from os.path import basename
        for i, song in enumerate(self.playlist.songs):
            listbox.insert("end", f"{i+1}. {basename(song)}")

        # Double-click plays selected song
        def on_double_click(event):
            sel = listbox.curselection()
            if not sel:
                return
            idx = sel[0]
            # set current index and play
            self.playlist.current = idx
            self._close_playlist_window()
            self.play()
            self.play_button.config(text="Pause")

        listbox.bind("<Double-Button-1>", on_double_click)

        # Close button
        btn_close = ttk.Button(self.playlist_window, text="Close", command=self._close_playlist_window)
        btn_close.pack(pady=6)

        # store listbox for possible refresh
        self._playlist_listbox = listbox

    def _close_playlist_window(self):
        if self.playlist_window and tk.Toplevel.winfo_exists(self.playlist_window):
            try:
                self.playlist_window.grab_release()
            except:
                pass
            self.playlist_window.destroy()
        self.playlist_window = None
        self._playlist_listbox = None
        
    # === DISPLAY ===

    def update_song_label(self):
        song = self.playlist.current_song()
        if song:
            from os.path import basename
            current_idx = self.playlist.current + 1
            total_songs = len(self.playlist.songs)
            self.song_label.config(text=f"[{current_idx}/{total_songs}] {basename(song)}")
        else:
            self.song_label.config(text="No song loaded")

    def update_time_display(self):
        if self.player.is_busy():
            current = self.player.get_pos()
            length = self.player.get_song_length()

            self.current_time_label.config(text=format_time(current))
            self.total_time_label.config(text=format_time(length))

            # Progress bar
            if length > 0:
                self.progress_bar.set((current / length) * 100)

        self.root.after(1000, self.update_time_display)
