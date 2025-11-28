

class Item:
    def __init__(self, name: str, item_data):
        self.name = name
        
        self.inspect = item_data["inspect"]
        self.movable = item_data["movable"]
        self.usable = item_data["usable"]
        self.room = item_data["room"]
        
    def on_inspect(self):
        pass
    
    def on_take(self):
        pass
    
    def on_drop(self):
        pass
    
    def on_use(self):
        pass