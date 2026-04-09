import json
import os

DATA_INIT = {
    "cash" : 50,
    "blocked_games" : {"aviador": False, "blackjack": True, "poker": True},
    "leaderboard" : []
}

data = DATA_INIT.copy ()

def save ():
    with open ("partida.json", "w") as f: 
        json.dump(data,f)

def load (): 
    global data 
    if os.path.exists("partida.json"):
        with open ("partida.json", "r") as f: 
            data = json.load(f)

def reset ():
    global data 
    data = DATA_INIT.copy()
    save ()