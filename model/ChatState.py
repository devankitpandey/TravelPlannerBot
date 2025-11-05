from typing import TypedDict, List

from pydantic import BaseModel


class ChatState(BaseModel):
    input:str
    output:str = None
    history:List = []

    def as_dict(self)->dict:
        return  self.model_dump(exclude_none=True)
