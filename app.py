import random
import tkinter as tk
from tkinter import scrolledtext

INVENTORY_LIMIT = 5
ENDING_CLOSE_DELAY_MS = 60_000
SERIF_FONT = "Georgia"
BG_STONE = "#211b1b"
BG_PANEL = "#332b29"
FG_PARCHMENT = "#eadfc8"
FG_GOLD = "#c5a15b"
FG_MUTED = "#b9a98c"
BTN_BURGUNDY = "#702f3b"
BTN_BURGUNDY_ACTIVE = "#914553"
BTN_STONE_GREY = "#555452"
BTN_STONE_GREY_ACTIVE = "#70706d"

STORY = {
    "title": "Escape.",
    "start": "beginning",
    "rooms": {
        "beginning": {
            "name": "The Beginning",
            "description": (
                "You are in a dark cavern.\n"
                "It is hard to see more than a few feet in front of you."
            ),
            "directions": {"Right": "hall", "Left": "stairs"},
            "direction_requirements": {"Right": ["Lighter"], "Left": ["Lighter"]},
            "items": [
                "Lighter",
                "Note",
            ],
            "item_descriptions": {
                "Note": (
                    "F R L L F R R F F R"
                ),
            },
        },
        "hall": {
            "name": "The Hall",
            "description": (
                "A dark hall stretches out in front of you.\n"
                "You can't see the end."
            ),
            "directions": {"Forward": "cave", "Back": "beginning"},
            "direction_requirements": {"Forward": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "cave": {
            "name": "The Cave",
            "description": (
                "A wide circular room opens up to you.\n"
                "The walls are covered in old paintings.\n"
                "There is a Rusty chest in the room. It needs a matching key. \n"
                "There also seems to be a Silver door in the ceiling. You need the key and a ladder."
            ),
            "directions": {"Up": "exit", "Back": "hall"},
            "direction_requirements": {"Up": ["Silver key", "Ladder"], "Back": ["Lighter"]},
            "items": ["Silver key"],
            "item_requirements": {"Silver key": ["Rusty key"]},
        },
        "stairs": {
            "name": "The Stairwell",
            "description": (
                "Before you can take another step, the ground opens up into a bottomless pit. \n"
                "The pit grows stairs."
            ),
            "directions": {"Down": "start", "Back": "beginning"},
            "direction_requirements": {"Down": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "start": {
            "name": "The Start",
            "maze": True,
            "description": (
                "The start.\n"
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Forward": "maze1", "Back": "stairs"},
            "direction_requirements": {"Forward": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "maze1": {
            "name": "The Maze",
            "maze": True,
            "description": (
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Right": "maze2", "Back": "start"},
            "wrong_directions": {
                "Left": "Dead end",
            },
            "direction_requirements": {"Right": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "maze2": {
            "name": "The Maze",
            "maze": True,
            "description": (
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Left": "maze3", "Back": "start"},
            "wrong_directions": {
                "Right": "Dead end",
                "Forward": "Dead end",
            },
            "direction_requirements": {"Left": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "maze3": {
            "name": "The Maze",
            "maze": True,
            "description": (
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Left": "maze4", "Back": "start"},
            "wrong_directions": {
                "Forward": "Dead end",
            },
            "direction_requirements": {"Left": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "maze4": {
            "name": "The Maze",
            "maze": True,
            "description": (
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Forward": "maze5", "Back": "start"},
            "wrong_directions": {
                "Left": "Dead end",
            },
            "direction_requirements": {"Forward": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "maze5": {
            "name": "The Maze",
            "maze": True,
            "description": (
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Right": "maze6", "Back": "start"},
            "direction_requirements": {"Right": ["Lighter"],  "Back": ["Lighter"]},
            "items": [],
        },
        "maze6": {
            "name": "The Maze",
            "maze": True,
            "description": (
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Right": "maze7", "Back": "start"},
            "wrong_directions": {
                "Forward": "Dead end",
            },
            "direction_requirements": {"Right": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "maze7": {
            "name": "The Maze",
            "maze": True,
            "description": (
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Forward": "maze8", "Back": "start"},
            "wrong_directions": {
                "Left": "Dead end",
            },
            "direction_requirements": {"Forward": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "maze8": {
            "name": "The Maze",
            "maze": True,
            "description": (
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Forward": "maze9", "Back": "start"},
            "direction_requirements": {"Forward": ["Lighter"],  "Back": ["Lighter"]},
            "items": [],
        },
        "maze9": {
            "name": "The Maze",
            "maze": True,
            "description": (
                "Make the right choice. Stone surrounds you on all sides.\n"
                "You have only so many choices."
            ),
            "directions": {"Right": "bar", "Back": "start"},
            "wrong_directions": {
                "Forward": "Dead end",
            },
            "direction_requirements": {"Right": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "bar": {
            "name": "The Bar",
            "description": (
                "An old bar feels out of place in a place like this.\n"
                "It doesn't even seem stocked up.\n"
                "The 1950s vibe is welcomed however."
            ),
            "directions": {"Forward": "corridor", "Left": "storage", "Back": "start"},
            "direction_requirements": {"Forward": ["Lighter"], "Left": ["Lighter"], "Back": ["Lighter"]},
            "items": ["Bedroom One key"],
        },
        "storage": {
            "name": "Storage",
            "description": (
                "A dingy storage closet. Nothing special."
            ),
            "directions": {"Back": "bar"},
            "direction_requirements": {"Back": ["Lighter"]},
            "items": ["Ladder"],
        },
        "corridor": {
            "name": "The Corridor",
            "description": (
                "A small break. A short walk.\n"
                "This feels much cozier than it should."
            ),
            "directions": {"Left": "library", "Back": "bar"},
            "direction_requirements": {"Left": ["Lighter"], "Back": ["Lighter"]},
            "items": [],
        },
        "library": {
            "name": "The Library",
            "description": (
                "An endless library.\n"
                "Shelves that don't make sense. Curly ladders that have no purpose.\n"
                "You could stay here forever.\n\n"
                "There are three locked rooms labeled 'B'."
            ),
            "directions": {"Left": "bed3", "Right": "bed2", "Forward": "bed1", "Back": "corridor"},
            "direction_requirements": {"Left": ["Lighter"], "Right": ["Lighter"], "Forward": ["Lighter"], "Back": ["Lighter"]},
            "direction_use_requirements": {"Left": ["Bedroom Three key"], "Right": ["Bedroom Two key"], "Forward": ["Bedroom One key"]},
            "items": [],
        },
        "bed1": {
            "name": "Bedroom One",
            "description": (
                "What is a bedroom doing next to a library...?\n"
                "A cute little room with a single bed and a small wardrobe."
            ),
            "directions": {"Back": "library"},
            "direction_requirements": {"Back": ["Lighter"]},
            "items": ["Bedroom Two key"],
        },
        "bed2": {
            "name": "Bedroom Two",
            "description": (
                "What is a bedroom doing next to a library...?\n"
                "A decent sized room with a queen bed and a small closet."
            ),
            "directions": {"Back": "library"},
            "direction_requirements": {"Back": ["Lighter"]},
            "items": ["Bedroom Three key"],
        },
        "bed3": {
            "name": "Bedroom Three",
            "description": (
                "What is a bedroom doing next to a library...?\n"
                "A large room with a king bed and a walk-in closet."
            ),
            "directions": {"Back": "library"},
            "direction_requirements": {"Back": ["Lighter"]},
            "items": ["Rusty key"],
        },
        "exit": {
            "name": "The Exit",
            "description": (
                "You did it.\n"
                "The sun blinds you.\n"
                "Was it worth it?"
            ),
            "ending": True,
        },
    },
}


class TextAdventure:
    """Manage player state and display a story through a Tkinter interface."""

    def __init__(self, root, story):
        self.root = root
        self.story = story
        self.current_room = story["start"]
        self.inventory = []
        self.room_revealed = False
        self.room_items = {
            room_key: list(room.get("items", []))
            for room_key, room in story["rooms"].items()
        }
        # Keep each room's messages and unlocked items when the player returns.
        self.room_messages = {room_key: [] for room_key in story["rooms"]}
        self.maze_direction_history = []
        self.unlocked_items = {room_key: set() for room_key in story["rooms"]}
        self.unlocked_directions = {room_key: set() for room_key in story["rooms"]}
        # Track the multi-step selection and use flow in the inventory screen.
        self.inventory_open = False
        self.selected_item = None
        self.use_target_mode = False
        self.ended = False
        self.exit_close_after_id = None

        self.root.title(story["title"])
        self.root.geometry("960x700")
        self.root.minsize(800, 600)
        self.root.configure(bg=BG_STONE)

        self.title_label = tk.Label(
            root,
            text=story["title"],
            font=(SERIF_FONT, 26, "bold"),
            bg=BG_STONE,
            fg=FG_GOLD,
            pady=16,
        )
        self.title_label.pack(fill=tk.X)

        self.story_text = scrolledtext.ScrolledText(
            root,
            height=10,
            wrap=tk.WORD,
            font=(SERIF_FONT, 20),
            bg=BG_PANEL,
            fg=FG_PARCHMENT,
            insertbackground=FG_PARCHMENT,
            relief=tk.FLAT,
            padx=16,
            pady=14,
            state=tk.DISABLED,
        )
        self.story_text.pack(fill=tk.BOTH, expand=True, padx=16, pady=(0, 12))

        self.actions_frame = tk.Frame(root, bg=BG_STONE)
        self.actions_frame.pack(fill=tk.X, padx=16, pady=(0, 8))

        self.inventory_button = tk.Button(
            root,
            text="Inventory",
            command=self.show_inventory,
            font=(SERIF_FONT, 11),
            bg=BTN_BURGUNDY,
            fg=FG_PARCHMENT,
            activebackground=BTN_BURGUNDY_ACTIVE,
            activeforeground=FG_PARCHMENT,
            relief=tk.FLAT,
            padx=12,
            pady=8,
        )
        self.inventory_button.pack(fill=tk.X, padx=16, pady=(0, 4))

        self.status_label = tk.Label(
            root,
            text="Choose what to do next.",
            anchor=tk.W,
            bg=BG_STONE,
            fg=FG_MUTED,
            padx=16,
            pady=8,
        )
        self.status_label.pack(fill=tk.X)

        self.show_room()

    def show_room(self, message=None, scroll_to_room=False):
        """Display the current room, its message history, and available actions."""
        room = self.story["rooms"][self.current_room]
        entry_message = message if scroll_to_room else None
        if message:
            self.room_messages[self.current_room].append(message)

        # Redraw from the current state so messages and available actions stay in sync.
        self.inventory_button.configure(
            text=f"Inventory ({len(self.inventory)}/{INVENTORY_LIMIT})"
        )
        self.story_text.configure(state=tk.NORMAL)
        self.story_text.delete("1.0", tk.END)
        self.story_text.insert(tk.END, room["name"] + "\n\n")
        if entry_message:
            self.story_text.insert(tk.END, entry_message + "\n\n")
        self.story_text.insert(tk.END, room["description"])
        if room.get("maze") and self.maze_direction_history:
            self.story_text.insert(
                tk.END,
                "\n\nDirections picked so far: "
                + ", ".join(self.maze_direction_history),
            )
        room_messages = self.room_messages[self.current_room]
        if entry_message:
            room_messages = room_messages[:-1]
        for room_message in room_messages:
            self.story_text.insert(tk.END, "\n\n" + room_message)
        self.story_text.configure(state=tk.DISABLED)
        self.story_text.see("1.0" if scroll_to_room else tk.END)

        for widget in self.actions_frame.winfo_children():
            widget.destroy()

        self.ended = room.get("ending", False)
        if self.ended and self.exit_close_after_id is None:
            self.exit_close_after_id = self.root.after(
                ENDING_CLOSE_DELAY_MS, self.root.destroy
            )
        if self.inventory_open:
            if self.use_target_mode and self.selected_item:
                self.status_label.configure(
                    text=f"Choose what to unlock with {self.selected_item}."
                )
                for target in self.get_unlockable_items(self.selected_item):
                    self.add_action_button(
                        f"Unlock: {target}",
                        lambda target_item=target: self.unlock_item(target_item),
                    )
                room = self.story["rooms"][self.current_room]
                for direction in self.get_unlockable_directions(
                    self.selected_item
                ):
                    destination = room["directions"][direction]
                    destination_name = self.story["rooms"][destination]["name"]
                    self.add_action_button(
                        f"Unlock: {destination_name} door",
                        lambda heading=direction: self.unlock_direction(heading),
                    )
                self.add_action_button(
                    "Back to item", self.cancel_item_use, back_button=True
                )
            elif self.selected_item:
                self.status_label.configure(
                    text=f"Selected: {self.selected_item}"
                )
                if self.selected_item != "Lighter":
                    if self.selected_item == "Note":
                        self.add_action_button(
                            f"Read: {self.selected_item}", self.read_selected_item
                        )
                    else:
                        self.add_action_button(
                            f"Use: {self.selected_item}", self.choose_item_use
                        )
                self.add_action_button(
                    f"Drop: {self.selected_item}",
                    lambda: self.drop_item(self.selected_item),
                )
                self.add_action_button(
                    "Back to inventory", self.back_to_inventory, back_button=True
                )
            else:
                self.status_label.configure(text="Select an item to use or drop.")
                for item in self.inventory:
                    self.add_action_button(
                        f"Select: {item}",
                        lambda item_name=item: self.select_inventory_item(item_name),
                    )
                self.add_action_button(
                    "Back to room", self.close_inventory, back_button=True
                )
            return

        if self.ended:
            self.status_label.configure(
                text="The End. The game will close in 1 minute."
            )
            return

        directions = self.available_directions()
        available_items = self.get_available_items()
        self.status_label.configure(text="What do you do?")

        direction_column = tk.Frame(self.actions_frame, bg=BG_STONE)
        direction_column.pack(
            side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 4)
        )
        item_column = tk.Frame(self.actions_frame, bg=BG_STONE)
        item_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(4, 0))

        if not self.room_revealed:
            self.add_action_button(
                "Look", self.look_around, parent=direction_column
            )

        if self.room_revealed:
            direction_options = [
                (
                    direction,
                    lambda target=destination, heading=direction: self.go_to(
                        target, heading
                    ),
                    direction == "Back",
                )
                for direction, destination in directions.items()
            ]
            direction_options.extend(
                (
                    direction,
                    lambda heading=direction: self.try_wrong_direction(heading),
                    direction == "Back",
                )
                for direction in room.get("wrong_directions", {})
            )
            if room.get("maze"):
                random.shuffle(direction_options)
            for direction, command, is_back in direction_options:
                self.add_action_button(
                    f"Go {direction}",
                    command,
                    parent=direction_column,
                    back_button=is_back,
                )
            for item in available_items:
                self.add_action_button(
                    item,
                    lambda item_name=item: self.take_item(item_name),
                    parent=item_column,
                )

    def add_action_button(self, text, command, parent=None, back_button=False):
        """Create a consistently styled button in the current action panel."""
        button = tk.Button(
            self.actions_frame if parent is None else parent,
            text=text,
            command=command,
            font=(SERIF_FONT, 11),
            bg=BTN_STONE_GREY if back_button else BTN_BURGUNDY,
            fg=FG_PARCHMENT,
            activebackground=(
                BTN_STONE_GREY_ACTIVE if back_button else BTN_BURGUNDY_ACTIVE
            ),
            activeforeground=FG_PARCHMENT,
            relief=tk.FLAT,
            padx=12,
            pady=9,
            wraplength=400,
            justify=tk.LEFT,
        )
        button.pack(fill=tk.X, pady=4)

    def look_around(self):
        """Reveal the current room's directions and items."""
        available_items = self.get_available_items()
        locked_items = self.get_locked_items()

        messages = []
        if available_items:
            messages.append(f"You see: {', '.join(available_items)}.")
        if locked_items:
            locked_descriptions = []
            for required_items in locked_items.values():
                if all(required in self.inventory for required in required_items):
                    locked_descriptions.append(
                        f"Use {', '.join(required_items)} to unlock it."
                    )
                else:
                    locked_descriptions.append(
                        f"You need {', '.join(required_items)} to unlock it."
                    )
            messages.extend(dict.fromkeys(locked_descriptions))
        if not available_items and not locked_items:
            messages.append("You don't see anything you can take.")

        self.room_revealed = True
        self.show_room(" ".join(messages))

    def get_available_items(self):
        """Return uncollected room items whose requirements are met."""
        room = self.story["rooms"][self.current_room]
        available = []
        for item in self.room_items[self.current_room]:
            requirements = room.get("item_requirements", {}).get(item, [])
            if item in self.inventory or self.missing_item_requirements(item):
                continue
            if requirements and item not in self.unlocked_items[self.current_room]:
                continue
            available.append(item)
        return available

    def get_locked_items(self):
        """Return locked room items and their missing or usable prerequisites."""
        room = self.story["rooms"][self.current_room]
        locked_items = {}
        for item in self.room_items[self.current_room]:
            if item in self.inventory:
                continue
            missing_items = self.missing_item_requirements(item)
            if missing_items:
                locked_items[item] = missing_items
            elif (
                room.get("item_requirements", {}).get(item)
                and item not in self.unlocked_items[self.current_room]
            ):
                locked_items[item] = room["item_requirements"][item]
        return locked_items

    def missing_item_requirements(self, item):
        """Return the required items not currently in the player's inventory."""
        room = self.story["rooms"][self.current_room]
        requirements = room.get("item_requirements", {}).get(item, [])
        return [required for required in requirements if required not in self.inventory]

    def available_directions(self):
        """Return directions whose required items are in the player's inventory."""
        room = self.story["rooms"][self.current_room]
        requirements = room.get("direction_requirements", {})
        use_requirements = room.get("direction_use_requirements", {})
        return {
            direction: destination
            for direction, destination in room.get("directions", {}).items()
            if all(
                item in self.inventory
                for item in requirements.get(direction, [])
            )
            and (
                not use_requirements.get(direction)
                or direction in self.unlocked_directions[self.current_room]
            )
        }

    def show_inventory(self):
        """Show inventory items that can be selected for use or dropping."""
        contents = "\n".join(f"- {item}" for item in self.inventory)
        if not contents:
            contents = "Your inventory is empty."
        self.inventory_open = True
        self.selected_item = None
        self.use_target_mode = False
        self.show_room(f"Inventory:\n{contents}")

    def close_inventory(self):
        """Return from inventory actions to the current room."""
        self.inventory_open = False
        self.selected_item = None
        self.use_target_mode = False
        self.show_room()

    def select_inventory_item(self, item):
        """Select an inventory item before choosing an action for it."""
        if item not in self.inventory:
            return

        self.selected_item = item
        self.use_target_mode = False
        message = f"Selected {item}."
        if item != "Note":
            item_description = self.find_item_description(item)
            if item_description:
                message += f"\n{item_description}"
        self.show_room(message)

    def back_to_inventory(self):
        """Return to the inventory list from a selected item's actions."""
        self.selected_item = None
        self.use_target_mode = False
        self.show_room()

    def read_selected_item(self):
        """Display the selected note's text."""
        if self.selected_item not in self.inventory:
            return

        description = self.find_item_description(self.selected_item)
        if description is None:
            self.show_room(f"There is nothing written in {self.selected_item}.")
            return
        self.show_room(description)

    def choose_item_use(self):
        """Show use targets for the selected inventory item."""
        if self.selected_item not in self.inventory:
            return

        item_targets = self.get_unlockable_items(self.selected_item)
        direction_targets = self.get_unlockable_directions(self.selected_item)
        if not item_targets and not direction_targets:
            self.show_room(f"You can't use {self.selected_item} here.")
            return

        self.use_target_mode = True
        self.show_room(f"Choose what to unlock with {self.selected_item}.")

    def get_unlockable_items(self, item):
        """Return locked items this inventory item can unlock in this room."""
        room = self.story["rooms"][self.current_room]
        requirements = room.get("item_requirements", {})
        return [
            target
            for target, required_items in requirements.items()
            if item in required_items
            and target not in self.unlocked_items[self.current_room]
            and not self.missing_item_requirements(target)
        ]

    def get_unlockable_directions(self, item):
        """Return doors this inventory item can unlock in the current room."""
        room = self.story["rooms"][self.current_room]
        use_requirements = room.get("direction_use_requirements", {})
        direction_requirements = room.get("direction_requirements", {})
        return [
            direction
            for direction, required_items in use_requirements.items()
            if item in required_items
            and direction not in self.unlocked_directions[self.current_room]
            and all(
                required in self.inventory
                for required in direction_requirements.get(direction, [])
            )
        ]

    def cancel_item_use(self):
        """Return to the selected inventory item after viewing use targets."""
        self.use_target_mode = False
        self.show_room()

    def unlock_item(self, target):
        """Unlock a room item using the selected inventory item."""
        if self.selected_item not in self.inventory:
            return
        if target not in self.get_unlockable_items(self.selected_item):
            self.show_room(f"You can't unlock {target} with {self.selected_item}.")
            return

        item = self.selected_item
        self.unlocked_items[self.current_room].add(target)
        self.inventory_open = False
        self.selected_item = None
        self.use_target_mode = False
        self.show_room(f"You use {item} to unlock: {target}.")

    def unlock_direction(self, direction):
        """Unlock a room direction using the selected inventory item."""
        if self.selected_item not in self.inventory:
            return
        if direction not in self.get_unlockable_directions(self.selected_item):
            self.show_room(
                f"You can't unlock {direction} with {self.selected_item}."
            )
            return

        item = self.selected_item
        self.unlocked_directions[self.current_room].add(direction)
        destination = self.story["rooms"][self.current_room]["directions"][direction]
        destination_name = self.story["rooms"][destination]["name"]
        self.inventory_open = False
        self.selected_item = None
        self.use_target_mode = False
        self.show_room(f"You use {item} to unlock the {destination_name} door.")

    def drop_item(self, item):
        """Drop an inventory item into the current room."""
        if item not in self.inventory:
            return

        self.inventory.remove(item)
        room_items = self.room_items[self.current_room]
        if item not in room_items:
            room_items.append(item)
        self.inventory_open = False
        self.selected_item = None
        self.use_target_mode = False
        self.show_room(f"You dropped {item} here.")

    def take_item(self, item):
        """Add an item from the current room to the player's inventory."""
        room_items = self.room_items[self.current_room]
        if item not in room_items or item in self.inventory:
            return

        missing_items = self.missing_item_requirements(item)
        if missing_items:
            self.show_room(
                f"You need {', '.join(missing_items)} to get {item}."
            )
            return
        requirements = self.story["rooms"][self.current_room].get(
            "item_requirements", {}
        ).get(item, [])
        if requirements and item not in self.unlocked_items[self.current_room]:
            self.show_room(
                f"Use {', '.join(requirements)} to unlock {item} before taking it."
            )
            return
        if len(self.inventory) >= INVENTORY_LIMIT:
            self.show_room(
                f"Your inventory is full ({INVENTORY_LIMIT} items). "
                "Drop an item before taking anything else."
            )
            return

        self.inventory.append(item)
        room_items.remove(item)
        message = f"Added {item} to your inventory."
        if item != "Note":
            item_description = self.find_item_description(item)
            if item_description:
                message += f"\n{item_description}"
        self.show_room(message)

    def find_item_description(self, item):
        """Return description text for an item if the story provides it."""
        for room in self.story["rooms"].values():
            description = room.get("item_descriptions", {}).get(item)
            if description:
                return description
        return None

    def _record_maze_direction(self, direction, destination=None):
        """Track choices made in the maze and clear them after leaving it."""
        if self.story["rooms"][self.current_room].get("maze", False):
            self.maze_direction_history.append(direction)
        if destination and not self.story["rooms"][destination].get("maze", False):
            self.maze_direction_history.clear()

    def go_to(self, destination, direction):
        """Move to a room selected by the player."""
        room = self.story["rooms"][self.current_room]
        if room.get("directions", {}).get(direction) != destination:
            self.show_room(
                f"Story setup error: direction '{direction}' is not available."
            )
            return
        requirements = room.get("direction_requirements", {}).get(direction, [])
        missing_items = [item for item in requirements if item not in self.inventory]
        if missing_items:
            self.show_room(
                f"You need {', '.join(missing_items)} to go {direction}."
            )
            return
        use_requirements = room.get("direction_use_requirements", {}).get(
            direction, []
        )
        if (
            use_requirements
            and direction not in self.unlocked_directions[self.current_room]
        ):
            self.show_room(
                f"Use {', '.join(use_requirements)} to unlock {direction}."
            )
            return

        self._record_maze_direction(direction, destination)
        self.current_room = destination
        self.room_revealed = False
        self.room_messages[destination] = []
        self.show_room(scroll_to_room=True)

    def try_wrong_direction(self, direction):
        """Handle a deliberately incorrect maze direction."""
        room = self.story["rooms"][self.current_room]
        wrong_directions = room.get("wrong_directions", {})
        if direction not in wrong_directions:
            self.show_room(
                f"Story setup error: direction '{direction}' is not a wrong path."
            )
            return

        result = wrong_directions[direction]
        if isinstance(result, dict):
            message = result.get(
                "message", f"The path to {direction} is a dead end."
            )
            destination = result.get("destination")
            if destination:
                if destination not in self.story["rooms"]:
                    self.show_room(
                        f"Story setup error: wrong direction '{direction}' "
                        "points to a missing room."
                    )
                    return
                self._record_maze_direction(direction, destination)
                self.current_room = destination
                self.room_revealed = False
                self.room_messages[destination] = []
                self.show_room(message, scroll_to_room=True)
                return
        else:
            message = result

        self._record_maze_direction(direction)
        self.show_room(f"You try {direction}. {message}")


def main():
    """Validate the story data and start the application."""
    if STORY["start"] not in STORY["rooms"]:
        raise ValueError("STORY['start'] must match a room key in STORY['rooms'].")

    # Requirements can refer to items in any room, so collect all item names first.
    known_items = {
        item
        for room in STORY["rooms"].values()
        for item in room.get("items", [])
    }

    # Validate room, direction, and item references before creating the game window.
    for room_key, room in STORY["rooms"].items():
        for destination in room.get("directions", {}).values():
            if destination not in STORY["rooms"]:
                raise ValueError(
                    f"Room '{room_key}' points to missing room '{destination}'."
                )
        for item in room.get("item_descriptions", {}):
            if item not in room.get("items", []):
                raise ValueError(
                    f"Room '{room_key}' has a description for unknown item "
                    f"'{item}'."
                )
        for direction, result in room.get("wrong_directions", {}).items():
            if direction in room.get("directions", {}):
                raise ValueError(
                    f"Room '{room_key}' uses '{direction}' as both a correct "
                    "and wrong direction."
                )
            if isinstance(result, dict):
                destination = result.get("destination")
                if destination and destination not in STORY["rooms"]:
                    raise ValueError(
                        f"Room '{room_key}' has wrong direction '{direction}' "
                        f"pointing to missing room '{destination}'."
                    )
        for direction, required_items in room.get(
            "direction_requirements", {}
        ).items():
            if direction not in room.get("directions", {}):
                raise ValueError(
                    f"Room '{room_key}' has requirements for unknown direction "
                    f"'{direction}'."
                )
            for item in required_items:
                if item not in known_items:
                    raise ValueError(
                        f"Room '{room_key}' requires unknown item '{item}'."
                    )
        for direction, required_items in room.get(
            "direction_use_requirements", {}
        ).items():
            if direction not in room.get("directions", {}):
                raise ValueError(
                    f"Room '{room_key}' has use requirements for unknown "
                    f"direction '{direction}'."
                )
            for item in required_items:
                if item not in known_items:
                    raise ValueError(
                        f"Room '{room_key}' requires unknown item '{item}' "
                        f"to unlock direction '{direction}'."
                    )
        for item, required_items in room.get("item_requirements", {}).items():
            if item not in room.get("items", []):
                raise ValueError(
                    f"Room '{room_key}' has requirements for unknown item '{item}'."
                )
            for required_item in required_items:
                if required_item not in known_items:
                    raise ValueError(
                        f"Room '{room_key}' requires unknown item "
                        f"'{required_item}' to get '{item}'."
                    )

    root = tk.Tk()
    TextAdventure(root, STORY)
    root.mainloop()


if __name__ == "__main__":
    main()
