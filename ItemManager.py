import json
from Item import Item

class ItemManager:
    def __init__(self):
        self.items = {}
        
        with open("items.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            
            for item_name, item_data in data["items"].items():
                self.items[item_name.upper()] = Item(item_name, item_data)
                                
    def has_item(self, name: str):
        return name.upper() in self.items
                
    def get_item(self, name: str):
        return self.items[name.upper()]
    
    def item_name(self, name: str):
        return self.items[name.upper()].name