import os
import msvcrt as msc
import json as js

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NOTE = os.path.join(BASE_DIR, "notes.json")

def load_notes():
    if not os.path.exists(NOTE):
        with open(NOTE, "w", encoding="utf-8") as f:
            js.dump({"notes": []}, f, indent=4)
        return []
    with open(NOTE, "r", encoding="utf-8") as f:
        return js.load(f).get("notes", [])

def save_notes(notes):
    with open(NOTE, "w", encoding="utf-8") as f:
        js.dump({"notes": notes}, f, indent=4)

def edit_note(note):
    os.system("cls")
    print("Current title: " + note["title"])
    new_title = input("New title (leave empty to keep): ")
    if new_title.strip():
        note["title"] = new_title.strip()

    print("\nWrite the note content. Empty line to finish.\n")
    lines = []
    while True:
        line = input()
        if line == "":
            os.system("cls")
            break
        lines.append(line)
    if lines:
        note["content"] = "\n".join(lines)

def get_key():
    key = msc.getch()
    if key in (b'\x00', b'\xe0'):
        key = msc.getch()
    return key

def choose_menu(options):
    choice = 0
    last_choice = -1
    for i in range(len(options)):
        prefix = "> - " if i == choice else "  - "
        print(prefix + options[i])
    print("\nUse up/down arrows and Enter.")

    while True:
        key = get_key()
        if key == b'\r':
            return choice
        elif key == b'\x1b':
            return -1
        elif key == b'H':
            choice = (choice - 1) % len(options)
        elif key == b'P':
            choice = (choice + 1) % len(options)

        if choice != last_choice:
            print(f"\033[{len(options)+2}A", end="")
            for i in range(len(options)):
                prefix = "> - " if i == choice else "  - "
                print(prefix + options[i])
            print("\nUse up/down arrows and Enter.")
            last_choice = choice

def maincicle():
    ascii_art = """
    __  __       _   _       _        
    |  \/  | ___ | \ | | ___ | | _____ 
    | |\/| |/ _ \|  \| |/ _ \| |/ / __|
    | |  | | (_) | |\  | (_) |   <\\__ \\
    |_|  |_|\___/|_| \_|\\___/|_|\\_\\___/
    """
    print(ascii_art)
    notes = load_notes()
    main_options = [n["title"] for n in notes] + ["Add new note"]
    selected_idx = choose_menu(main_options)

    if selected_idx == -1:
        return

    if selected_idx == len(main_options) - 1:
        new_note = {"id": len(notes)+1, "title": "New note", "content": ""}
        edit_note(new_note)
        notes.append(new_note)
        save_notes(notes)
        return

    note = notes[selected_idx]
    os.system("cls")
    print("Selected note: " + note["title"])
    print(note["content"] + "\n")

    note_options = ["Edit", "Delete", "Back"]
    selected_option = choose_menu(note_options)

    if selected_option == -1 or selected_option == 2:
        os.system("cls")
        return
    elif selected_option == 0:
        edit_note(note)
        save_notes(notes)
    elif selected_option == 1:
        del notes[selected_idx]
        save_notes(notes)

while True:
    maincicle()