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
        root.geometry("990x720")
        root.minsize(830, 620)
        dark, panel, mint = "#0b1d22", "#163139", "#84edc1"
        root.configure(bg=dark)

        def row(parent, color=dark):
            frame = tk.Frame(parent, bg=color)
            frame.pack(fill="x", padx=18, pady=4)
            return frame

        def label(parent, text, size=10, color=mint):
            return tk.Label(parent, text=text, bg=parent["bg"], fg=color,
                            font=("Segoe UI", size, "bold"), anchor="w")

        def control(parent, text, action):
            button = tk.Button(parent, text=text, command=action, bg="#23505a",
                               fg="white", activebackground=mint, disabledforeground="#96afb5",
                               relief="flat", padx=9, pady=5, font=("Segoe UI", 10))
            button.pack(side="left", padx=2)
            self.controls.append(button)
            return button

        self.controls = []
        header = row(root)
        label(header, "GREENHOUSE AFTER DARK", 16).pack(side="left")
        label(header, "EDEN’S WAKE    /    SECTOR 07", 10, "#adc6ce").pack(side="right")
        bar = row(root)
        label(bar, "Gardener  ").pack(side="left")
        self.name = ttk.Entry(bar, width=17)
        self.name.pack(side="left", padx=4)
        control(bar, "New shift", self.start)
        self.save_btn = control(bar, "Save", self.save)
        control(bar, "Load", self.load)
        self.stats = label(bar, "Start or load a shift", 10, "white")
        self.stats.pack(side="right")

        meters = row(root, panel)
        self.meters = {}
        for title in ("OXYGEN", "GARDEN", "NOISE"):
            box = tk.Frame(meters, bg=panel)
            box.pack(side="left", expand=True, fill="x", padx=12, pady=7)
            caption = label(box, title + "    —")
            caption.pack(fill="x")
            gauge = tk.Canvas(box, height=7, width=120, bg="#39535a", highlightthickness=0)
            gauge.pack(fill="x", pady=4)
            # A relative width keeps the meter accurate when the window changes size.
            fill = tk.Frame(gauge, bg=mint)
            self.meters[title] = caption, fill

        nav = row(root)
        self.location = label(nav, "Awaiting shift", 12, "white")
        self.location.pack(side="left")
        self.go = control(nav, "No side route", self.visit)
        tools = row(root)
        self.take = control(tools, "No pickup", self.collect)
        self.tools = {}
        for name in game.ITEMS:
            self.tools[name] = control(tools, name.title(), lambda n=name: self.item(n))
        for button in [self.go, self.take, self.save_btn, *self.tools.values()]:
            button.config(state="disabled")
        self.hint = label(root, "   Bright buttons show usable supplies. Finish with 50+ garden and 5 or fewer noise marks.", 10)
        self.hint.pack(fill="x", padx=12)
        footer = tk.Frame(root, bg=dark)
        footer.pack(side="bottom", fill="x", padx=18, pady=10)
        self.buttons = {}
        for key in "ABC":
            button = tk.Button(footer, text=key, state="disabled", anchor="w",
                               bg=panel, fg="white", activebackground=mint, relief="flat",
                               font=("Segoe UI", 11), padx=12, pady=6,
                               command=lambda k=key: self.choose(k))
            button.pack(fill="x", pady=2)
            button.bind("<Configure>", lambda e: e.widget.config(wraplength=max(100, e.width-38)))
            self.buttons[key] = button
        self.story = ScrolledText(root, wrap="word", height=8, bg="#e7f3ed", fg="#102b2b",
                                  padx=16, pady=12, font=("Segoe UI", 11), relief="flat")
        self.story.pack(fill="both", expand=True, padx=18, pady=6)
        self.story.insert("end", "Night shift  /  Oxygen garden\n\nKeep the crew breathing through ten decisions. Each turn costs 5 oxygen. At zero, the shift ends. Look for side routes in scenes 3 and 7.")
        self.story.config(state="disabled")

    def meter(self, key, value, maximum, status, color):
        caption, fill = self.meters[key]
        unit = "%" if key == "OXYGEN" else ""
        caption.config(text=f"{key}    {value}{unit}   /   {status}", fg=color)
        fill.config(bg=color)
        fill.place(x=0, y=0, relheight=1, relwidth=min(1, value / maximum))

    def visit(self):
        if game.travel(self.state):
            self.refresh("Transit used 5 oxygen. Pick one action to return.")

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
        finished = game.finished(s)
        self.stats.config(text=s["name"][:16] + ("   /   Damper on" if s["equipped"] else ""))
        air, score, noise = s["oxygen"], s["garden_points"], s["noise_marks"]
        green, amber, red = "#84edc1", "#ffce77", "#ff938e"
        self.meter("OXYGEN", air, 100, "EMPTY" if not air else "LOW" if air <= 25 else "Stable",
                   red if air <= 25 else green)
        self.meter("GARDEN", score, 135, "Goal 50+", green if score >= 50 else amber)
        self.meter("NOISE", noise, 23, "Over 5" if noise > 5 else "Limit 5", red if noise > 5 else green)
        self.location.config(text="Shift ended" if finished else game.current_room(s).name)
        dest = game.route(s)
        self.go.config(text=f"Visit {dest.name} (-5 oxygen)" if dest else "No side route",
                       state="normal" if dest and air > 5 else "disabled")
        self.hint.config(text="Supplies: " + (", ".join(s["inventory"]) or "Empty"))
        pickup = game.available(s)
        self.take.config(text="Collect " + pickup if pickup else "No pickup",
                         state="normal" if pickup else "disabled")
        for name, button in self.tools.items():
            usable = s["detour"] != "inside" and not finished and not s["in_service"] and name in s["inventory"]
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
        self.story.yview_moveto(0)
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

