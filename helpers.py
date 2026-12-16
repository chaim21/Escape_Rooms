import db
from datetime import timedelta , datetime

def is_valid_booking(booking):
    room = db.get_room_by_id_db(booking.room_id)
    if not room:
        return False , "room not found"
    if not room["is_active"]:
        return False , "room not active"
    team = db.get_team_by_id_db(booking.team_id)
    if not team:
        return False , "team not found"
    if team["players_count"] > room["max_players"]:
        return False , "Too many players"
    if not is_valid_time(room_id=room["id"],new_start=booking.start_time,duration=room["duration_minutes"]):
        return False , "Time unavailable"
    return True , None

def is_valid_time(room_id, new_start , duration):
    bookings = db.get_all_active_bookings_db(room_id)
    if not bookings:
        return True 
    new_end = new_start + timedelta(minutes=duration)
    for b in bookings:
        old_start = b["start_time"]
        old_end = old_start + timedelta(minutes=duration)
        print(new_end)
        print(old_start)
        print(old_end)
        if new_end > old_start and new_start < old_end:
            return False
    return True

def is_valid_cancel(time):
    if time <= datetime.now():
        return False
    return True

    