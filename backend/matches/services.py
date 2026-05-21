import json 
from core.mongo import db

def insert_match_data():

    with open('data/events.json') as f:
        events = json.load(f)

    db.events.insert_many(events)