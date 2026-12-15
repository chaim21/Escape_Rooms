from fastapi import FastAPI ,HTTPException
from moodels import Team , Room
import db


app = FastAPI()

@app.get("/rooms/{room_id}")
def get_room_by_id(room_id:int):
    room = db.get_room_by_id_db(room_id)
    if not room:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    return {"success":True, "data":room}

@app.put("/rooms/{room_id}")
def update_room(room_id:int,room:Room):
    room1 = db.get_room_by_id_db(room_id)
    if not room1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    new_room = db.update_room_db(room_id,room)
    return {"success":True, "data":new_room}

@app.delete("/rooms/{room_id}")
def delete_room(room_id:int):
    room1 = db.get_room_by_id_db(room_id)
    if not room1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    new_room = db.delete_room_db(room_id)
    return {"success":True, "data":new_room}

@app.patch("/rooms/{room_id}/active")
def change_room_active(room_id:int):
    room1 = db.get_room_by_id_db(room_id)
    if not room1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    active = not bool(room1["is_active"])
    new_room = db.change_active_db(room_id,active)
    return {"success":True, "data":new_room}

@app.get("/teams/{team_id}")
def get_team_by_id(team_id:int):
    team = db.get_team_by_id_db(team_id)
    if not team:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"team not found"})
    return {"success":True, "data":team}

@app.put("/teams/{team_id}")
def update_team(team_id:int,team:Team):
    t1 = db.get_team_by_id_db(team_id)
    if not t1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"team not found"})
    t2 = db.update_team_db(team_id,team)
    return {"success":True, "data":t2}

@app.delete("/teams/{team_id}")
def delete_team(team_id:int):
    t1 = db.get_team_by_id_db(team_id)
    if not t1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"team not found"})
    d = db.delete_team_db(team_id)
    return {"success":True, "data":d}

@app.get("rooms/{room_id}/puzzles")
def get_all_puzzles():
    ...

@app.post("/rooms",status_code=201)
def create_room(room:Room):
    r1 = db.add_room_db(room)
    return {"success":True, "data":r1}

@app.get("/rooms")
def get_all_rooms():
    rooms = db.get_all_rooms_db()
    return {"success":True, "data":rooms}

@app.get("/teams")
def get_all_teams():
    teams = db.get_all_teams_db()
    return {"success":True, "data":teams}

@app.post("/teams",status_code=201)
def create_team(team:Team):
    t1 = db.add_room_db(team)
    return {"success":True, "data":t1}

