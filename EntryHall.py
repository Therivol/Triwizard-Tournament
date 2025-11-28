from Room import Room

class EntryHall(Room):
    def __init__(self):
        super().__init__("Entry Hall")
                                
        self.items.add("lectern")
        self.items.add("SPELL-BOOK")
        
    def on_take(self, item_name: str):
        pass