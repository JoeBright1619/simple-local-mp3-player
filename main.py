import ctypes
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)  # 1 = SYSTEM_AWARE
except:
    pass
from ui.app import MusicApp
import tkinter as tk

if __name__ == "__main__":
    root = tk.Tk()
    app = MusicApp(root)
    root.mainloop()
