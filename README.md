# Simple Local MP3 Player

A simple local audio/MP3 music player built with Python, tkinter, pygame, pillow, and mutagen.

## Prerequisites

Make sure you have Python 3.8+ installed on your system.

## Setup Instructions

1. **Clone or open the project folder:**
   ```bash
   cd d:/projects/Python/music_player
   ```

2. **Set up a Virtual Environment (Optional but recommended):**
   * **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   * **Windows (CMD):**
     ```cmd
     python -m venv venv
     .\venv\Scripts\activate.bat
     ```
   * **Linux/macOS:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To start the application, run the `main.py` file:

```bash
python main.py
```

## Building the Executable (Distributable App)

The application can be compiled into a standalone executable using **PyInstaller** and the provided `main.spec` configuration.

To build the executable:

1. Ensure your virtual environment is active and all dependencies (including `pyinstaller`) are installed.
2. Run the following command:
   ```bash
   pyinstaller --noconfirm main.spec
   ```
3. Once the build is complete, you will find the compiled application in the `dist/music_player` directory.
4. Run the executable from the `dist/music_player` folder:
   * **Windows:** Double-click `music_player.exe` or run:
     ```powershell
     .\dist\music_player\music_player.exe
     ```
