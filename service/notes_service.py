from typing import Literal
from fastapi import Query, Response
from models.notes_model import Notes

def get_notes_service(response:Response ,limit:int=5,offset:int=0,status:Literal["active", "inactive"] | None = Query(None)):
    result=Notes.notes
    if(status):
        result=[note for note in Notes.notes if note.status=="active"]
    total=len(result)
    result=result[offset:offset+limit]
    response.headers["Total-count"]=str(total) 
    return {
        "message":"Notes Fetched", 
        "data":result
    }

def post_notes_service(my_note:Notes):
    Notes.notes.append(my_note)
    return Notes.notes