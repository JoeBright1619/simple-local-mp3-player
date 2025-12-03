import sys, os

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):  # Running inside the .exe
        return os.path.join(sys._MEIPASS, relative_path)
    return relative_path
