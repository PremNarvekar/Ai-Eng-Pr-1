from pydantic import BaseModel
from datetime import datetime

class Message(BaseModel):
  role:str 

  content: str 

  tokens_used: int

  timestamp:str


