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