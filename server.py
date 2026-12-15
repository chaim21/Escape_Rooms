from fastapi import FastAPI


app = FastAPI()

@app.post("/rooms")
def create_room(room)