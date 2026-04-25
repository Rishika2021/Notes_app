from typing import Literal
from models.notes_model import Notes
from fastapi import APIRouter, Query, Response
import service.notes_service

router=APIRouter()
@router.get("/notes")
def get_notes(response:Response ,limit:int=5,offset:int=0,status:Literal["active", "inactive"] | None = Query(None)):
    return service.notes_service.get_notes_service(response,limit,offset,status)

@router.post("/postNotes")
def post_notes_service(my_note:Notes):
    return service.notes_service.post_notes_service(my_note)