
import textwrap
import os
import json
from ItemManager import ItemManager
from RoomManager import RoomManager

class Game:
    def __init__(self):
        self.title = "Triwizard Tournament Task #3"
        self.running = True
        self.inventory = {"TEST"}
        self.num_deaths = 0
        
        self.save_file = open("savefile.txt", "a")
        
        self.item_manager = ItemManager()
        
        self.room_manager = RoomManager(self, self.item_manager)
        self.current_room = self.room_manager.get_room("Entry")
        
        self.clear_screen = False
        self.last_action = ""
        
        self.frame_information = ""
        self.action_information = ""
    
        
        self.disabled_cmds = []
                
        self.wrap_width = 100
        
        self.load_commands()
        
    def load_commands(self, filename="commands.json"):
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.commands = []
        self.cmd_lengths = []
        self.cmd_helps = []
        self.cmd_names = []
        self.cmd_dict = {}
        self.cmd_word_to_index = {}

        for i, cmd in enumerate(data["commands"]):
            self.commands.append(cmd["aliases"])
            self.cmd_lengths.append(cmd["length"])
            self.cmd_helps.append(cmd["help"])
            self.cmd_names.append(cmd["name"])

            for alias in cmd["aliases"]:
                self.cmd_dict[alias.upper()] = i
                        
        
    def get_command(self, preline=""):
        if preline:
            line = preline
        
        else:
            self.output_divider()
            line = input("What would you like to do? ('help' for actions):\n> ")
            self.save_file.write(line + "\n")
            
        if line:
            self.last_action = "'" + line.strip() + "'"
        else:
            return
        self.action_information = ""
            
        words = line.strip().upper().split()
        
        word_len = len(words)
        
        # Check valid cmd
        if (word_len == 0 or words[0] not in self.cmd_dict):
            self.action_information += "Invalid Command."
            return
        
        # Check valid args
        cmd_word = words[0]
        cmd = self.cmd_dict[cmd_word]
        if (word_len != self.cmd_lengths[cmd]):
            self.help(cmd)
            return
            
        # Check for disabled cmd
        if (cmd in self.disabled_cmds):
            self.action_information += f"You cannot use {self.cmd_names[cmd]} now."
            return

        
        # PARSE COMMANDS
        
        if cmd == self.cmd_dict["QUIT"]:
            self.quit()
        
        elif cmd == self.cmd_dict["SCRPT"]:
            with open("savefile.txt", "r") as f:
                for line in f:
                    self.get_command(line)
        
        elif cmd == self.cmd_dict["HELP"]:
            self.help()
        
        elif cmd == self.cmd_dict["INV"]:
            self.out_inventory()
        
        elif cmd == self.cmd_dict["INSPECT"]:
            if word_len != 2:
                self.help(cmd)
                return
            
            self.inspect(words[1])
            
        elif cmd == self.cmd_dict["TAKE"]:
            if word_len != 2:
                self.help(cmd)
                return
            
            self.take(words[1])
            
        elif cmd == self.cmd_dict["DROP"]:
            if word_len != 2:
                self.help(cmd)
                return
            
            self.drop(words[1])
        
        
    
    def death(self, death_msg: str):
        self.num_deaths += 1
        self.current_room = self.room_manager.get_room("Entry")
        self.inventory = []
        
        self.outputn(death_msg + f" You have died {self.num_deaths} time(s). You have been returned to the Entry Hall.") 
        
        
    def start(self):
        # self.frame_information = "Welcome, wizard, to the 3rd Triwizard task of the 2025 annual Triwizard tournament."
        # self.outputn("Welcome, wizard, to the 3rd Triwizard task of the 2025 annual Triwizard tournament.")
        
        try:
            self.output_frame()
            while (self.running):
                self.get_command()
                self.output_frame()
                
            self.save_file.close()
        except KeyboardInterrupt:
            pass
            
            
    def output_frame(self):
        if self.clear_screen:
            os.system('cls' if os.name == 'nt' else 'clear')
        
        # Title
        self.output_title()
        
        # Frame Info
        if self.frame_information:
            self.outputn(self.frame_information)
            self.output_divider()
        
        # Room Information
        self.outputn(("Room: " + self.current_room.name).rjust(self.wrap_width))
        self.outputn(self.current_room.room_information)
        
        if len(self.current_room.dropped_items) != 0:
            self.output("Lying on the floor, you also see:")
            dropped_text = ",\n".join([self.item_manager.item_name(item) for item in self.current_room.dropped_items])
            self.outputn(dropped_text)
        
        # Action
        if self.last_action:
            self.output_divider()
            self.outputn(("Last Action: " + self.last_action).rjust(self.wrap_width))
            self.outputn(self.action_information)
            
    
    def outputn(self, text: str):
        self.output(text + "\n")
        
    def output(self, text: str):
        #  self.output_divider()
        sections = text.split("\n")
        for section in sections:
            wrapped = textwrap.fill(section, width=self.wrap_width)
            print(wrapped)
        
    def output_title(self):
        print("=" * self.wrap_width)
        print(self.title.upper().center(self.wrap_width))
        print("=" * self.wrap_width)
        
        
    def output_divider(self):
        print('-' * self.wrap_width)
        
    def win(self):
        self.outputn("Win!!")
        
        
        
    # COMMANDS
    
    def quit(self):
        self.action_information += "You cannot just quit. The only way out is through."
    
    def out_inventory(self):
        if not self.inventory:
            self.action_information += "You are carrying nothing."
        else:
            self.action_information += "You are carrying:\n"
            items_text = ",\n".join(self.inventory)
            self.action_information += items_text
    
    def inspect(self, item: str):
        if self.item_manager.has_item(item):
            item = self.item_manager.get_item(item)
            self.action_information += item.inspect
            
        else:
            self.action_information += "You cannot inspect that"
            
    def take(self, item: str):
        print(item)
        item = item.upper()
        if self.current_room.has_item(item):
            self.current_room.take(item)
            self.action_information += self.item_manager.item_name(item) + " acquired."
        else:
            self.action_information += "You cannot take that"
        
        self.inventory.add(item)
            
    def drop(self, item: str):
        item = item.upper()
        if item in self.inventory:
            self.current_room.drop(item)
            self.inventory.remove(item)
            self.action_information += f"{self.item_manager.item_name(item)} dropped."
        else:
            self.action_information += "You cannot drop that"
            
        
    def help(self, command=-1):
        if command >= 0:
            self.action_information += f"* Incorrect usage of {self.cmd_names[command]} *\n"
            self.action_information += self.cmd_helps[command]
            
        else:
            self.output_divider()
            for help in self.cmd_helps:
                if help != "":
                    self.action_information += help + "\n"
                    
    def calculate_score(self):
        pass
        