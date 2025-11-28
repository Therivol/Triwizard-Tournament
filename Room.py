

class Room:
    def __init__(self, name: str):
        self.name = name
        self.room_information = ""
        self.items = set()
        self.dropped_items = set()
        self.item_manager = None
        self.game = None
        
    def reset(self):
        pass
    
    def has_item(self, item_name: str):
        return item_name in self.items
        
    def take(self, item_name: str):
        self.on_take(item_name)
        self.items.remove(item_name)
        
    def drop(self, item_name: str):
        self.on_take(item_name)
        self.dropped_items.add(item_name)
    
    def use(self, item_name: str):
        self.on_use(item_name)

    def cast(self, spell_name: str, target: str):
        self.on_cast(spell_name, target)

    
    def on_drop(self, item_name: str):
        pass
    
    def on_use(self, item_name: str):
        pass

    def on_cast(self, spell_name: str, target: str):
        pass
    
    def on_take(self, item_name: str):
        pass
    
