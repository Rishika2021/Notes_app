from typing import Literal

from pydantic import BaseModel, Field
class Notes(BaseModel):
    id:int
    note_title:str = Field(max_length=50)
    note_desc:str
    status:Literal["active","inactive"]
    

notes=[
    Notes(id=1, note_title='Notes part 1', note_desc="This is your notes part 1",status="active"),
    Notes(id=2, note_title="Notes part 2",note_desc="This is your notes part 2",status="active")
]