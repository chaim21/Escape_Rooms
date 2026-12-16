from fastapi import FastAPI ,HTTPException , status
from moodels import Team , Room ,Puzzle , Booking
import db
from helpers import is_valid_booking , is_valid_cancel
app = FastAPI()

#rooms
@app.get("/rooms/{room_id}")
def get_room_by_id(room_id:int):
    room = db.get_room_by_id_db(room_id)
    if not room:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    return {"success":True, "data":room}

#rooms
@app.put("/rooms/{room_id}")
def update_room(room_id:int,room:Room):
    room1 = db.get_room_by_id_db(room_id)
    if not room1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    new_room = db.update_room_db(room_id,room)
    return {"success":True, "data":new_room}

#rooms
@app.delete("/rooms/{room_id}")
def delete_room(room_id:int):
    room1 = db.get_room_by_id_db(room_id)
    if not room1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    booking = db.get_all_active_bookings_db(room_id)
    if booking:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail= {"success":False, "data":"This room has active bookings."})
    new_room = db.delete_room_db(room_id)
    return {"success":True, "data":new_room}

#rooms
@app.patch("/rooms/{room_id}/active")
def change_room_active(room_id:int):
    room1 = db.get_room_by_id_db(room_id)
    if not room1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    active = not bool(room1["is_active"])
    new_room = db.change_active_db(room_id,active)
    return {"success":True, "data":new_room}

#teams
@app.get("/teams/{team_id}")
def get_team_by_id(team_id:int):
    team = db.get_team_by_id_db(team_id)
    if not team:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"team not found"})
    return {"success":True, "data":team}

#teams
@app.put("/teams/{team_id}")
def update_team(team_id:int,team:Team):
    t1 = db.get_team_by_id_db(team_id)
    if not t1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"team not found"})
    t2 = db.update_team_db(team_id,team)
    return {"success":True, "data":t2}

#teams
@app.delete("/teams/{team_id}")
def delete_team(team_id:int):
    t1 = db.get_team_by_id_db(team_id)
    if not t1:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"team not found"})
    t2 = db.get_all_active_bookings_db_by_team(team_id)
    if t2:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail= {"success":False, "data":"This team has active bookings."})
    d = db.delete_team_db(team_id)
    return {"success":True, "data":d}

#puzzles
@app.post("/rooms/{room_id}/puzzles")
def create_puzzle(room_id:int,puzzle:Puzzle):
    room = db.get_room_by_id_db(room_id)
    if not room:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    data = db.add_puzzle_db(puzzle,room_id)
    return {"success":True, "data":data}

#puzzles
@app.get("/rooms/{room_id}/puzzles")
def get_all_puzzles(room_id:int):
    room = db.get_room_by_id_db(room_id)
    if not room:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"room not found"})
    data = db.get_puzzle_by_id_db(id = room_id,val = "room_id")
    return {"success":True, "data":data}
    
#puzzles
@app.put("/puzzles/{puzzle_id}")
def update_puzzle(puzzle_id:int,puzzle:Puzzle):
    found = db.get_puzzle_by_id_db(puzzle_id,"id")
    if not found:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"puzzle not found"})
    data = db.update_puzzle_db(puzzle,puzzle_id)
    return {"success":True, "data":data}

#puzzles
@app.delete("/puzzles/{puzzle_id}")
def delete_puzzle(puzzle_id:int):
    found = db.get_puzzle_by_id_db(puzzle_id,"id")
    if not found:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"puzzle not found"})
    d = db.delete_puzzle_db(puzzle_id)
    return {"success":True, "data":d}
    
    
#rooms
@app.post("/rooms",status_code=201)
def create_room(room:Room):
    r1 = db.add_room_db(room)
    return {"success":True, "data":r1}

#rooms
@app.get("/rooms")
def get_all_rooms():
    rooms = db.get_all_rooms_db()
    return {"success":True, "data":rooms}

#teams
@app.get("/teams")
def get_all_teams():
    teams = db.get_all_teams_db()
    return {"success":True, "data":teams}

#teams
@app.post("/teams",status_code=201)
def create_team(team:Team):
    t1 = db.add_team_db(team)
    return {"success":True, "data":t1}

#bookings
@app.get("/bookings")
def get_all_bookings():
    data = db.get_all_bookings_db()
    return {"success":True, "data":data}

#bookings
@app.post("/bookings")
def create_booking(booking:Booking):
    valid , msg = is_valid_booking(booking)
    if not valid:
        raise HTTPException(status_code=404,detail= {"success":False, "data":msg})
    b = db.add_booking_db(booking)
    return {"success":True, "data":b}

#bookings
@app.get("/bookings/{id}")
def get_booking_by_id(id:int):
    booking = db.get_booking_by_id_db(id)
    if not booking:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"booking not found"})
    return {"success":True, "data":booking}

#bookings
@app.patch("/bookings/{id}/cancel")
def cancel_booking(id:int):
    booking = db.get_booking_by_id_db(id)
    if not booking:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"booking not found"})
    if not is_valid_cancel(booking["start_time"]):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail= {"success":False, "data":"An order that has already begun cannot be cancelled."})
    d = db.cancel_booking_db(booking["id"])
    return {"success":True, "data":d}

#game
@app.post("/bookings/{booking_id}/start")
def create_game(booking_id:int):
    found = db.get_booking_by_id_db(booking_id)
    if not found:
        raise HTTPException(status_code=404,detail= {"success":False, "data":"booking not found"})
    d = db.strat_game_db(booking_id)
    return {"success":True, "data":d}

#game
@app.post("/games/{game_id}/puzzles/{puzzle_id}/answer")
def get_answer(game_id:int,puzzle_id:int):
    ...
    