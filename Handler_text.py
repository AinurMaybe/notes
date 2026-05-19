from const import *


class Handler():
    def __init__(self,file_name):
        self.file_name = file_name
        self.notes = {}
    
    def read_notes(self):
        with open(
            self.file_name,'r', encoding='utf-8'
        )as file:
            data = file.read()
            notes = data.split('\n↓\n')
            self.notes = {}
            for note in notes:
                name, text, tags = note.split('\n||')
                tags = tags.strip().split('~')
                self.notes[name] = {TEXT: text, TAGS: tags}
            return self.notes
        
    def write_notes(self):
        with open(
            self.file_name,'w', encoding='utf-8'
        )as file:
            data = ''
            for note in self.notes:
                tags = '~'.join(self.notes[note][TAGS])
                text = self.notes[note][TEXT]
                data += f'{note}\n||{text}\n||{tags}\n↓\n'
            data = data.strip()[:-2]
            file.write(data)

    def filter_notes(self,tag):
        notes = self.read_notes()
        filtered = {}
        for note in notes:
            if tag in notes[note][TAGS]:
                filtered[note] = notes[note]
        return filtered
    