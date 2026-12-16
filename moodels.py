from pydantic import BaseModel , Field
from typing import Literal
from datetime import datetime

class Room(BaseModel):
    name:str = Field(min_length=1)
    difficulty:str = Literal["EASY","MEDIUM","HARD"]
    duration_minutes:int = Field(gt=0)
    max_players:int = Field(ge=2)

class Team(BaseModel):
    name:str = Field(min_length=1)
    players_count:int = Field(gt=0)

class Puzzle(BaseModel):
    question:str = Field(min_length=5)
    answer:str = Field(min_length=1)
    puzzle_type:str = Literal["TEXT","NUMBER"]
    hint:str = Field(min_length=5)

class Booking(BaseModel):
    room_id: int = Field(gt=0)
    team_id: int = Field(gt=0)
    start_time: datetime
