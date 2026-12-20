"""Steps 14–15. Tkinter displays the state. game_logic owns the rules."""
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText
from threading import Thread
from queue import Queue, Empty
import game_logic as game
from weather_api import get_weather


class GreenhouseGUI:
    def __init__(self, root):
        self.root = root
        self.state = None
        root.title("Greenhouse After Dark")
        root.geometry("880x700")
        root.configure(bg="#102b25")
        tk.Label(root, text="GREENHOUSE AFTER DARK", bg="#102b25", fg="#bbf7cc",
                 font=("Segoe UI", 19, "bold")).pack(pady=12)
        bar = ttk.Frame(root)
        bar.pack()
        ttk.Label(bar, text="Name ").pack(side="left")
        self.name = ttk.Entry(bar)
        self.name.pack(side="left")
        self.controls = []
        for title, action in [("New shift", self.start), ("Save", self.save),
                              ("Load", self.load), ("Fertilizer", lambda: self.item("fertilizer")),
                              ("Damper", lambda: self.item("damper"))]:
            button = ttk.Button(bar, text=title, command=action)
            button.pack(side="left", padx=3)
            self.controls.append(button)
        # Keep the new actions on their own line so long labels do not clip.
        tools = ttk.Frame(root)
        tools.pack()
        self.take = ttk.Button(tools, text="Collect", command=self.collect, state="disabled")
        self.take.pack(side="left")
        self.controls.append(self.take)
        self.tools = {}
        for name in game.PICKUPS.values():
            button = ttk.Button(tools, text=name.title(), state="disabled",
                                command=lambda n=name: self.item(n))
            button.pack(side="left", padx=2)
            self.controls.append(button)
            self.tools[name] = button
        self.stats = tk.Label(root, text="Start a shift or load a checkpoint. Aim for 50+ points and at most 5 noise.",
                              bg="#102b25", fg="white", font=("Segoe UI", 11))
        self.stats.pack(pady=10)
        self.story = ScrolledText(root, wrap="word", height=12, bg="#f2f8ee",
                                  padx=14, pady=12, font=("Segoe UI", 11), state="disabled")
        # Reserve space for all three choices even when the story is long.
        footer = ttk.Frame(root)
        footer.pack(side="bottom", fill="x", padx=16, pady=12)
        self.buttons = {}
        for key in "ABC":
            # Capture the current letter so the three buttons do different things.
            button = tk.Button(footer, text=key, state="disabled", anchor="w",
                               wraplength=760, command=lambda k=key: self.choose(k))
            button.pack(fill="x", pady=3)
            self.buttons[key] = button
        self.story.pack(fill="both", expand=True, padx=16)

    def start(self):
        self.player_name = self.name.get().strip() or "Gardener"
        for button in self.controls + list(self.buttons.values()):
            button.config(state="disabled")
        self.stats.config(text="Checking Cincinnati weather…")
        # The worker only fetches data. Tkinter updates stay on the main thread.
        self.results = Queue()
        Thread(target=lambda: self.results.put(get_weather()), daemon=True).start()
        self.root.after(80, self.poll)

    def poll(self):
        try:
            weather = self.results.get_nowait()
        except Empty:
            self.root.after(80, self.poll)
            return
        self.state, report = game.start_shift(self.player_name, weather)
        for button in self.controls:
            button.config(state="normal")
        self.refresh(report)

    def refresh(self, message):
        s = self.state
        inventory = ", ".join(s["inventory"]) or "empty"
        self.stats.config(text=f"{s['name']}   |   Garden {s['garden_points']}   |   Noise {s['noise_marks']}   |   Oxygen {s['oxygen']}%"
                          f"\nSupplies: {inventory}   |   Damper equipped: {s['equipped']}")
        finished = game.finished(s)
        pickup = game.available(s)
        self.take.config(text="Collect " + pickup if pickup else "No pickup",
                         state="normal" if pickup else "disabled")
        for name, button in self.tools.items():
            usable = not finished and not s["in_service"] and name in s["inventory"]
            button.config(state="normal" if usable else "disabled")
        if s["oxygen"] == 0:
            body = "GAME OVER - Oxygen depleted. Emergency evacuation ordered."
        elif finished:
            body = "YOU WIN! Oxygen restored." if game.won(s["garden_points"], s["noise_marks"]) else "GAME OVER — Evacuation ordered."
        else:
            room = game.current_room(s)
            body = room.name + "\n\n" + room.description
        for key, button in self.buttons.items():
            button.config(text=key if finished else key + ". " + room.choices[key]["text"],
                          state="disabled" if finished else "normal")
        self.story.config(state="normal")
        self.story.delete("1.0", "end")
        self.story.insert("end", message + "\n\n" + body)
        self.story.config(state="disabled")

    def choose(self, key):
        result = game.make_decision(self.state, key)
        if result is not None:
            self.refresh(result)

    def collect(self):
        name = game.available(self.state)
        if game.collect(self.state):
            self.refresh("Collected " + name + ". " + game.ITEMS[name].description)

    def item(self, name):
        if self.state and not game.finished(self.state):
            self.refresh("Used " + name if game.use_item(self.state, name) else "Item unavailable or already at the limit.")

    def save(self):
        if self.state:
            try:
                game.save_game(self.state)
                self.refresh("Checkpoint saved.")
            except OSError as error:
                messagebox.showerror("Save failed", str(error))

    def load(self):
        saved = game.load_game()
        if saved is None:
            messagebox.showerror("Load failed", "No valid checkpoint found.")
            return
        self.state = saved  # Do not call start_shift again.
        self.refresh("Checkpoint restored.")


if __name__ == "__main__":
    root = tk.Tk()
    GreenhouseGUI(root)
    root.mainloop()

