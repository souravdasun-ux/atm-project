import os

def open_app(command):
    if "open chrome" in command:
        os.system("start chrome")
        return "Opening Chrome"

    if "open notepad" in command:
        os.system("notepad")
        return "Opening Notepad"

    return None
