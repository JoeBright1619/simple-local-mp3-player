import json
import os
from datetime import datetime, timedelta

HISTORY_FILE = "folder_history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return {}

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def get_folder_info(folder_path):
    history = load_history()
    return history.get(folder_path, None)

def update_folder_info(folder_path, playlist_order, last_index):
    history = load_history()
    history[folder_path] = {
        "playlist_order": playlist_order,
        "last_index": last_index,
        "last_played": datetime.now().isoformat()
    }
    save_history(history)

def was_recently_played(folder_path, days=2):
    info = get_folder_info(folder_path)
    if not info:
        return False
    last_played = datetime.fromisoformat(info["last_played"])
    return datetime.now() - last_played <= timedelta(days=days)
