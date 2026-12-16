from dotenv import load_dotenv
import os
load_dotenv()
import mysql.connector

def get_connetion():
    host = "localhost"
    port = "3306"
    user = os.getenv("USER")
    password = os.getenv("PASSWORD")
    database = os.getenv("DB_NAME")
    conn = mysql.connector.connect(host=host,port=port,user=user,password=password,database=database)
    return conn 

def init_tables():
    try:
        conn = get_connetion()
        cur = conn.cursor()
        cur.execute('''
        CREATE TABLE IF NOT EXISTS rooms(
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        difficulty VARCHAR(100) NOT NULL,
        duration_minutes INT NOT NULL,
        max_players INT NOT NULL,
        is_active BOOLEAN DEFAULT TRUE
        )
        ''')
        cur.execute('''
        CREATE TABLE IF NOT EXISTS teams (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        players_count INT NOT NULL
        )
        ''')
        cur.execute('''
        CREATE TABLE IF NOT EXISTS puzzles(
        id INT AUTO_INCREMENT PRIMARY KEY,
        room_id INT NOT NULL,
        question VARCHAR(250) NOT NULL,
        answer VARCHAR(250) NOT NULL,
        puzzle_type VARCHAR(100) NOT NULL,
        hint VARCHAR(250) NOT NULL
        )
        ''')
        cur.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
        id INT AUTO_INCREMENT PRIMARY KEY,
        room_id INT NOT NULL,
        team_id INT NOT NULL,
        start_time TIME,
        status VARCHAR(100) NOT NULL
        )
        ''')
        cur.execute('''
        CREATE TABLE IF NOT EXISTS games (
        id INT AUTO_INCREMENT PRIMARY KEY,
        booking_id INT NOT NULL,
        status VARCHAR(100) NOT NULL,
        time_used INT,
        hints_used INT,
        mistakes INT,
        solved_count INT,
        score INT
        )
        ''')
        cur.execute('''
        CREATE TABLE IF NOT EXISTS game_puzzles (
        id INT AUTO_INCREMENT PRIMARY KEY,
        game_id INT NOT NULL,
        puzzle_id INT NOT NULL,
        is_solved BOOLEAN DEFAULT FALSE,
        hint_used INT
        )
        ''')
        conn.commit()

    except mysql.connector.Error:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

init_tables()

def add_room_db(room):
    try:
        conn = get_connetion()
        cur = conn.cursor()
        cur.execute('''
        INSERT INTO rooms(name,difficulty,duration_minutes,max_players)
        VALUES (%s,%s,%s,%s)''',(room.name,room.difficulty,room.duration_minutes,room.max_players))
        conn.commit()
        return cur.lastrowid
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def get_all_rooms_db():
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''SELECT * FROM rooms''')
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()

def get_room_by_id_db(id):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''SELECT * FROM rooms WHERE id = %s''',(id,))
        return cur.fetchone()
    finally:
        cur.close()
        conn.close()

def update_room_db(id,room):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''UPDATE rooms SET name = %s, difficulty = %s, duration_minutes = %s, max_players = %s WHERE id = %s''',(room.name,room.difficulty,room.duration_minutes,room.max_players,id))
        conn.commit()
        cur.execute("SELECT * FROM rooms WHERE id = %s",(id,))
        return cur.fetchone()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def delete_room_db(id):
    try:
        conn = get_connetion()
        cur = conn.cursor()
        cur.execute("DELETE FROM rooms WHERE id = %s",(id,))
        # cur.execute("DELETE FROM puzzles WHERE room_id = %s",(id,))
        # cur.execute("DELETE FROM bookings WHERE room_id = %s",(id,))
        conn.commit()
        if cur.rowcount == 1:
            return "Successfully deleted"
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()
    
def change_active_db(id,active):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute("UPDATE rooms SET is_active = %s WHERE id = %s",(active,id))
        conn.commit()
        cur.execute("SELECT * FROM rooms WHERE id = %s",(id,))
        return cur.fetchone()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def get_all_teams_db():
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''SELECT * FROM teams''')
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()

def add_team_db(team):
    try:
        conn = get_connetion()
        cur = conn.cursor()
        cur.execute('''
        INSERT INTO teams (name,players_count)
        VALUES (%s,%s)''',(team.name,team.players_count))
        conn.commit()
        return cur.lastrowid
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def get_team_by_id_db(id):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''SELECT * FROM teams WHERE id = %s''',(id,))
        return cur.fetchone()
    finally:
        cur.close()
        conn.close()   

def delete_team_db(id):
    try:
        conn = get_connetion()
        cur = conn.cursor()
        cur.execute("DELETE FROM teams WHERE id = %s",(id,))
        conn.commit()
        if cur.rowcount == 1:
            return "Successfully deleted"
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def update_team_db(id,data):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('UPDATE teams SET name = %s, players_count = %s WHERE id = %s',(data.name,data.players_count,id))
        conn.commit()
        cur.execute("SELECT * FROM teams WHERE id = %s",(id,))
        return cur.fetchone()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def get_all_puzzles_db():
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''SELECT * FROM puzzles''')
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()

def get_puzzle_by_id_db(id,val):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute(f'''SELECT * FROM puzzles WHERE {val} = {id}''')
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()

def add_puzzle_db(puzzle,room_id):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''
        INSERT INTO puzzles (room_id,question,answer,puzzle_type,hint)
        VALUES (%s,%s,%s,%s,%s)''',(room_id,puzzle.question,puzzle.answer,puzzle.puzzle_type,puzzle.hint))
        conn.commit()
        i =  cur.lastrowid
        cur.execute("SELECT * FROM puzzles WHERE id = %s",(i,))
        return cur.fetchone()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def update_puzzle_db(puzzle,id):
    try:
        conn = get_connetion()
        cur = conn.cursor()
        cur.execute('UPDATE puzzles SET question = %s, answer = %s, puzzle_type = %s, hint = %s WHERE id = %s',(puzzle.question,puzzle.answer,puzzle.puzzle_type,puzzle.hint,id))
        conn.commit()
        cur.execute("SELECT * FROM puzzles WHERE id = %s",(id,))
        return cur.fetchone()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def delete_puzzle_db(id):
    try:
        conn = get_connetion()
        cur = conn.cursor()
        cur.execute("DELETE FROM puzzles WHERE id = %s",(id,))
        conn.commit()
        if cur.rowcount == 1:
            return "Successfully deleted"
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def get_all_bookings_db():
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''SELECT * FROM bookings''')
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()

def get_all_active_bookings_db(id):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''SELECT * FROM bookings WHERE room_id = %s and status = %s ''',(id,"OPEN"))
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()

def get_booking_by_id_db(id):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''SELECT * FROM bookings WHERE id = %s''',(id,))
        return cur.fetchone()
    finally:
        cur.close()
        conn.close()

def add_booking_db(booking):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''
        INSERT INTO bookings (room_id,team_id,start_time,status)
        VALUES (%s,%s,%s,%s)''',(booking.room_id,booking.team_id,booking.start_time,"OPEN"))
        conn.commit()
        i =  cur.lastrowid
        cur.execute("SELECT * FROM bookings WHERE id = %s",(i,))
        return cur.fetchone()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def cancel_booking_db(id):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('UPDATE bookings SET status = %s WHERE id = %s',("CANCELLED",id))
        conn.commit()
        cur.execute("SELECT * FROM bookings WHERE id = %s",(id,))
        return cur.fetchone()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def get_all_active_bookings_db_by_team(id):
    try:
        conn = get_connetion()
        cur = conn.cursor(dictionary=True)
        cur.execute('''SELECT * FROM bookings WHERE team_id = %s and status = %s ''',(id,"OPEN"))
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()

def strat_game_db(booking_id):
    try:
        conn = get_connetion()
        cur = conn.cursor()
        cur.execute('''
        INSERT INTO games(booking_id,status,time_used,hints_used,mistakes,solved_count,score)
        VALUES (%s,%s)''',(booking_id,"IN_PROGRESS",0,0,0,0,0))
        conn.commit()
        return cur.lastrowid
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()