from const import *
import json


class Handler():
    def __init__(self,file_name):
        self.file_name = file_name
        self.notes = {}
    
    def read_notes(self):
        with open(
            self.file_name,'r', encoding='utf-8'
        )as file:
            self.notes = json.load(file)
            return self.notes
    def write_notes(self):
        with open(
            self.file_name,'w', encoding='utf-8'
        )as file:
            json.dump(self.notes,file)

    def filter_notes(self,tag):
        notes = self.read_notes()
        filtered = {}
        for note in notes:
            if tag in notes[note][TAGS]:
                filtered[note] = notes[note]
        return filtered