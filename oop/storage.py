import json
from abc import ABC, abstractmethod

notes=[]

class NoteStorage(ABC):
    @abstractmethod
    def save(self, notes):
        pass

    @abstractmethod
    def load(self):
        pass



class JsonStorage(NoteStorage):

    def __init__(self, filename):
        self.filename=filename

    def save(self, notes):
        with open(self.filename,"w") as f:
            json.dump(notes,f)
    def load(self):
        
        try:
            with open(self.filename,"r") as f:
                note= json.load(f)

        except FileNotFoundError:
            note=[]
        return note

# JsonStorage(notes.json).save("hi bro")

storage = JsonStorage("test_notes.json")
storage.save([{"title": "Git", "content": "version control", "studied": False}])
print(storage.load())