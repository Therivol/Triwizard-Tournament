import json
from EntryHall import EntryHall

class RoomManager:
    def __init__(self, game, item_manager):
        self.rooms = {}
        
        self.game = game
        self.item_manager = item_manager
        
        self.room_stack = []
        
        self.reset()
        
    def reset(self):
        self.rooms = {
            "ENTRY": EntryHall()
        }
        
        self.room_stack = [self.rooms["ENTRY"]]
        
        with open("rooms.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        
        room_data = data["rooms"]
        for room_name, room in self.rooms.items():
            room.room_information = room_data[room_name]["info"]
            room.name = room_data[room_name]["name"]
            room.game = self.game
            room.item_manager = self.item_manager
        
        
    def enter_room(self, room_name: str):
        self.room_stack.append(self.rooms[room_name.upper()])
        
    def exit_room(self):
        if len(self.room_stack) > 1:
            self.room_stack.pop()
    
    def get_room(self, room_name: str):
        return self.rooms[room_name.upper()]