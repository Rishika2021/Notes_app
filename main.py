from typing import Literal

from fastapi import FastAPI, Query, Response
from datetime import datetime, time, timezone
from models.notes_model import Notes
from routes import notes


app=FastAPI()

app.include_router(notes.router)


# notes=[
#     Notes(id=1, note_title='Notes part 1', note_desc="This is your notes part 1",status="active"),
#     Notes(id=2, note_title="Notes part 2",note_desc="This is your notes part 2",status="active")
# ]
@app.get("/health")
def health_check():
    return {
        "status":"up",
        "datetime":datetime.now(timezone.utc).isoformat()
    }

# @app.get("/notes")
# def get_notes(response:Response ,limit:int=5,offset:int=0,status:Literal["active", "inactive"] | None = Query(None)):
#     result=notes
#     if(status):
#         result=[note for note in notes if note.status=="active"]
#     total=len(result)
#     result=result[offset:offset+limit]
#     response.headers["Total-count"]=str(total) 
#     return {
#         "message":"Notes Fetched", 
#         "data":result
#     }
    # return notes

# @app.post("/postNotes")
# def post_notes(my_note:Notes):
#     notes.append(my_note)
#     return notes