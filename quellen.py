import tkinter as tk
from tkinter import ttk
import datetime

def main():
    program = PresentationProgram()

    program.window.mainloop()

class SaveNote:
    """
    Saves a specific type of note to a Text file for organization purposes.
    
    """
    def __init__(self, project_name, data_type, content):
        self.project_name = project_name
        self.type = data_type

    def save(self):
        pass

class PresentationProgram:
    """
    Creating GUI for the User.
    """
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Small Presentation Manager")
        self.note_types = ["Notiz", "Ziel", "Quelle", "Datum"]
        self.build_widgets()

    def build_widgets(self):
        name_entry = tk.Entry(self.window)
        name_entry.grid(column=0, row=0)

        info_frame = tk.LabelFrame(self.window, text= "Information hinzufügen")
        info_frame.grid(column=0, row=1)

        label_dropdown = ttk.Label(info_frame, text="Notizart wählen")
        label_dropdown.grid(column=0, row=0)

        info_dropdown = ttk.Combobox(info_frame, values=self.note_types)
        info_dropdown.grid(column=0, row=1)

        content = tk.Text(info_frame, height=4, width=15)
        content.grid(column=0, row=2)

        path_entry = ttk.Entry(self.window)
        path_entry.grid(column=0, row=2)
    
    def save_presentation(self):
        """Saves the directory and presentation name in a file for """
        pass 


if __name__=="__main__":
    main()