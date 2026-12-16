import json
import sqlite3
import threading
from abc import ABC, abstractmethod

# notes=[]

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

# storage = JsonStorage("test_notes.json")
# storage.save([{"title": "Git", "content": "version control", "studied": False}])
# print(storage.load())



class SqliteStorage(NoteStorage):
    def __init__(self,db_path="notes.db"):
        self.db_path=db_path
        self.conn=sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    title TEXT PRIMARY KEY COLLATE NOCASE,
                    content TEXT,
                    studied INTEGER DEFAULT 0
                )
            """)

    def save(self,notes):
        row=[
            (
                note["title"],
                note.get("content",""),
                int(bool(note.get("studied", False))),
            )
            for note in notes
        ]
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM notes")
            conn.executemany("INSERT INTO notes (title, content, studied) VALUES (?, ?, ?)",row,
            )

    def load(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("SELECT title, content, studied FROM notes").fetchall()
        return [{"title": r["title"], "content": r["content"],"studied": bool(r["studied"])}
                 for r in rows]



    def close(self):

        self.conn.close()




storage = SqliteStorage("test_notes.db")
storage.save([
    {"title": "Git", "content": "version control", "studied": False},
    {"title": "SQL", "content": "relational queries", "studied": True},
])
print(storage.load())

# Test overwriting/deleting via save()
storage.save([{"title": "Git", "content": "version control", "studied": True}])
print(storage.load())


def roundtrip(storage):
    storage.save([{"title": "A", "content": "x", "studied": True}])
    return storage.load()


print(roundtrip(JsonStorage("t.json")))
print(roundtrip(SqliteStorage("t.db")))



def check():
    try:
        print("thread:", storage.load())
    except Exception as e:
        print("thread error:", type(e).__name__)

t = threading.Thread(target=check)
t.start()
t.join()