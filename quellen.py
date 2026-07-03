import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from datetime import date
import os 


def main():
    program = PresentationProgram()

    program.window.mainloop()

class SaveNote:
    """
    Saves a specific type of note to a Text file for organization purposes.
    
    """
    def __init__(self, project_name, path, data_type, content):
        self.project_name = project_name
        self.path = path
        self.type = data_type
        self.content = content
        template = f"# {self.project_name}\n## Notiz\n## Ziel\n## Quelle\n## Datum"

        if f"{self.project_name}.md" not in os.listdir(self.path):
            with open(f"{self.path}/{self.project_name}.md", "w") as file:
                file.write(template)

        self.save_info()

    @staticmethod
    def save_paths(name, path):
        """Speichert Pfade von Projekten in Datei"""

        cwd = os.getcwd()  
        dir_list = os.listdir(cwd)


        if "paths.csv" in dir_list:
            
            with open("paths.csv", "a") as file:
                file.write(f"\n{name};{path}")

        else:
            with open("paths.csv", "w") as file:
                file.write(f"{name};{path}")

    @staticmethod
    def get_paths():
        """Gibt Dictionary von den Namen der Projekte und ihre Pfade zurück"""
        paths_dict = {}
        
        cwd = os.getcwd()  
        dir_list = os.listdir(cwd)

        if "paths.csv" in dir_list:
            with open("paths.csv", "r") as file:
                inhalt = file.read()
            
            inhalt = inhalt.split("\n")
            
            for line in inhalt:
                name, path = line.split(";")
                paths_dict[f"{name}"] = path
        return paths_dict

    def save_info(self):
        with open(f"{self.path}/{self.project_name}.md", "r") as file:
            old_content = file.read()

        content = self.insert_content(f"## {self.type}", old_content, self.content)
        with open(f"{self.path}/{self.project_name}.md", "w") as file:
            file.write(content)


    @staticmethod
    def insert_content(keyword, old_content, new_content):
        """Insert Text in a specific Position of the original text"""

        old_content = old_content.split("\n")
        insert_pos = old_content.index(keyword)
        content_top = old_content[:insert_pos + 1]
        content_bottom = old_content[insert_pos:]

        content_string = ""
        for line in content_top:
            content_string += line + "\n"
        content_string = content_string + new_content + "\n" + str(date.today()) +"\n"
        for line in content_bottom:
            content_string += line + "\n"

        return content_string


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
        label_name = ttk.Label(self.window, text="Name der Pesentation")
        label_name.grid(column=0, row=0, padx=10, pady=5)

        self.name_entry = tk.Entry(self.window)
        self.name_entry.grid(column=0, row=1, padx=10, pady=5)

        info_frame = tk.LabelFrame(self.window, text= "Information hinzufügen")
        info_frame.grid(column=0, row=2, padx=15, pady=10)

        label_dropdown = ttk.Label(info_frame, text="Notizart wählen")
        label_dropdown.grid(column=0, row=0, padx=10, pady=5)

        self.info_dropdown = ttk.Combobox(info_frame, values=self.note_types)
        self.info_dropdown.grid(column=0, row=1, padx=10, pady=10)

        self.content = tk.Text(info_frame, height=4, width=20)
        self.content.grid(column=0, row=2, padx=10, pady=10)

        button = ttk.Button(info_frame, text="Speichern", command=self.save_presentation)
        button.grid(column=0, row=3)

        # path_label = ttk.Label(self.window, text="Speicherort")
        # path_label.grid(column=0, row=3, padx=10, pady=5)

        # path_entry = ttk.Button(self.window, text="Ort auswählen", command= self.save_path())
        # path_entry.grid(column=0, row=4, padx=10, pady=3) 
    
    
    def save_presentation(self):
        """Speichert den Inhalt der GUI in der zugehörigen Datei."""
        
        name = self.name_entry.get()
        path_dict = SaveNote.get_paths()
        if name in path_dict:
            pres_path = path_dict[name]
        else:
            pres_path = filedialog.askdirectory()
            SaveNote.save_paths(name, pres_path)
        data_type = self.info_dropdown.get()
        text = self.content.get("1.0", "end")
        SaveNote(name, pres_path, data_type, text)

if __name__=="__main__":
    main()