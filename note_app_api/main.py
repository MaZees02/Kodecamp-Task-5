# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

app = FastAPI()
NOTES_DIR = "notes"

# Create the notes directory if it doesn't exist
os.makedirs(NOTES_DIR, exist_ok=True)

class NoteContent(BaseModel):
    content: str

# 1. Create a new note
@app.post("/notes/")
def create_note(title: str, note: NoteContent):
    filepath = os.path.join(NOTES_DIR, f"{title}.txt")
    if os.path.exists(filepath):
        raise HTTPException(status_code=400, detail="Note already exists.")
    try:
        with open(filepath, "w") as f:
            f.write(note.content)
        return {"message": "Note created."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 2. Read a note
@app.get("/notes/{title}")
def read_note(title: str):
    filepath = os.path.join(NOTES_DIR, f"{title}.txt")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Note not found.")
    try:
        with open(filepath, "r") as f:
            content = f.read()
        return {"title": title, "content": content}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 3. Update a note
@app.post("/notes/{title}")
def update_note(title: str, note: NoteContent):
    filepath = os.path.join(NOTES_DIR, f"{title}.txt")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Note not found.")
    try:
        with open(filepath, "w") as f:
            f.write(note.content)
        return {"message": "Note updated."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 4. Delete a note
@app.delete("/notes/{title}")
def delete_note(title: str):
    filepath = os.path.join(NOTES_DIR, f"{title}.txt")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Note not found.")
    try:
        os.remove(filepath)
        return {"message": "Note deleted."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
