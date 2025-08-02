from fastapi import FastAPI, HTTPException, Query, Path
from pydantic import BaseModel, EmailStr
from typing import Optional

app = FastAPI()

# In-memory dictionary to store contacts
contacts_db = {}

# Contact data model
class Contact(BaseModel):
    name: str
    phone: str
    email: EmailStr

# 1. Create a new contact
@app.post("/contacts/")
def create_contact(contact: Contact):
    try:
        if contact.name.lower() in contacts_db:
            raise HTTPException(status_code=400, detail="Contact already exists.")
        contacts_db[contact.name.lower()] = {
            "phone": contact.phone,
            "email": contact.email
        }
        return {"message": f"Contact '{contact.name}' created."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 2. Search contact by name (query parameter)
@app.get("/contacts/")
def get_contact(name: Optional[str] = Query(None)):
    try:
        if not name:
            return contacts_db
        contact = contacts_db.get(name.lower())
        if not contact:
            raise HTTPException(status_code=404, detail="Contact not found.")
        return {name: contact}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 3. Update a contact (path parameter)
@app.post("/contacts/{name}")
def update_contact(name: str = Path(...), contact: Contact = None):
    try:
        if name.lower() not in contacts_db:
            raise HTTPException(status_code=404, detail="Contact not found.")
        contacts_db[name.lower()] = {
            "phone": contact.phone,
            "email": contact.email
        }
        return {"message": f"Contact '{name}' updated."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 4. Delete a contact (path parameter)
@app.delete("/contacts/{name}")
def delete_contact(name: str = Path(...)):
    try:
        if name.lower() not in contacts_db:
            raise HTTPException(status_code=404, detail="Contact not found.")
        del contacts_db[name.lower()]
        return {"message": f"Contact '{name}' deleted."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
