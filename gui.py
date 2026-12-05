
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

from travel_options import city_data, hotels, restaurants, attractions, pet_hotels
from trips import add_option_to_trip
from budget import calculate_trip_cost

# Optional image support
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


# -----------------------------
# COLORS AND SETTINGS
# -----------------------------

NAVY = "#082F4F"
DARK_BLUE = "#063653"
TEAL = "#26A6A8"
LIGHT_TEAL = "#D8F4F0"
BACKGROUND = "#EFF4F8"
WHITE = "#FFFFFF"
TEXT = "#17324D"
MUTED = "#6B8295"

SAVED_TRIPS_FILE = "saved_trips.json"
ASSET_FOLDER = "assets"


class TravelMateApp:

    def __init__(self, root):
        self.root = root
        self.root.title("TravelMate - Travel Planner")
        self.root.geometry("1450x900")
        self.root.minsize(1100, 720)
        self.root.configure(bg=BACKGROUND)

        self.current_trip = None
        self.saved_trips = self.load_saved_trips()
        self.photo_references = []

        self.setup_styles()
        self.build_layout()
        self.show_home()

    # -----------------------------
    # LOAD AND SAVE TRIPS
    # -----------------------------

    def load_saved_trips(self):
        if not os.path.exists(SAVED_TRIPS_FILE):
            return []

        try:
            with open(SAVED_TRIPS_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save_trips(self):
        with open(SAVED_TRIPS_FILE, "w") as file:
            json.dump(self.saved_trips, file, indent=4)

    # -----------------------------
    # WINDOW STYLING
    # -----------------------------

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=WHITE,
            foreground=TEXT,
            rowheight=30,
            fieldbackground=WHITE
        )

        style.configure(
            "Treeview.Heading",
            background=NAVY,
            foreground=WHITE,
            font=("Arial", 10, "bold")
        )

    # -----------------------------
    # MAIN DASHBOARD LAYOUT
    # -----------------------------

    def build_layout(self):
        self.sidebar = tk.Frame(
            self.root,
            bg=NAVY,
            width=205
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        logo = tk.Label(
            self.sidebar,
            text="✈ TravelMate",
            bg=NAVY,
            fg=WHITE,
            font=("Arial", 23, "bold")
        )
        logo.pack(pady=(35, 5))

        tagline = tk.Label(
            self.sidebar,
            text="Plan smarter. Travel farther.",
            bg=NAVY,
            fg="#C8E8F2",
            font=("Arial", 9, "italic")
        )
        tagline.pack(pady=(0, 45))

        navigation = [
            ("⌂  Home", self.show_home),
            ("⌕  Browse Destinations", self.show_destinations),
            ("▣  My Trips", self.show_saved_trips),
            ("▦  Budget Calculator", self.show_budget),
            ("⚙  Settings", self.show_settings)
        ]

        for label, command in navigation:
            button = tk.Button(
                self.sidebar,
                text=label,
                command=command,
                bg=NAVY,
                fg=WHITE,
                activebackground=TEAL,
                activeforeground=WHITE,
                font=("Arial", 11),
                relief="flat",
                anchor="w",
                padx=18,
                pady=14,
                cursor="hand2"
            )
            button.pack(fill="x", padx=10, pady=4)

        bottom_text = tk.Label(
            self.sidebar,
            text="✈\n\nExplore. Plan. Travel.",
            bg=NAVY,
            fg="#75D6D8",
            font=("Arial", 17, "bold")
        )
        bottom_text.pack(side="bottom", pady=35)

        # Main content area
        self.main_area = tk.Frame(
            self.root,
            bg=BACKGROUND
        )
        self.main_area.pack(
            side="left",
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        # Top search bar
        top_bar = tk.Frame(
            self.main_area,
            bg=BACKGROUND
        )
        top_bar.pack(fill="x", pady=(0, 15))

        self.search_entry = tk.Entry(
            top_bar,
            font=("Arial", 12),
            relief="flat",
            bg=WHITE,
            fg=TEXT
        )
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=12,
            padx=(0, 15)
        )
        self.search_entry.insert(0, "Search destinations...")
        self.search_entry.bind("<Return>", self.search_destinations)

        pet_label = tk.Label(
            top_bar,
            text="🐾 Pet-Friendly Travel",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 10, "bold")
        )
        pet_label.pack(side="right", padx=10)

        # Dashboard content
        self.content = tk.Frame(
            self.main_area,
            bg=BACKGROUND
        )
        self.content.pack(fill="both", expand=True)

    # -----------------------------
    # CLEAR CONTENT AREA
    # -----------------------------

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

        self.photo_references = []

    # -----------------------------
    # IMAGE HELPER
    # -----------------------------

    def load_image(self, filename, size):
        if not PIL_AVAILABLE:
            return None

        path = os.path.join(ASSET_FOLDER, filename)

        if not os.path.exists(path):
            return None

        try:
            image = Image.open(path)
            image = image.resize(size)
            photo = ImageTk.PhotoImage(image)
            self.photo_references.append(photo)
            return photo
        except Exception:
            return None

    # -----------------------------
    # HOME DASHBOARD
    # -----------------------------

    def show_home(self):
        self.clear_content()

        layout = tk.Frame(self.content, bg=BACKGROUND)
        layout.pack(fill="both", expand=True)

        center = tk.Frame(layout, bg=BACKGROUND)
        center.pack(side="left", fill="both", expand=True)

        right = tk.Frame(layout, bg=BACKGROUND, width=285)
        right.pack(side="right", fill="y", padx=(15, 0))
        right.pack_propagate(False)

        # Hero banner
        hero = tk.Frame(
            center,
            bg=DARK_BLUE,
            height=195
        )
        hero.pack(fill="x", pady=(0, 18))
        hero.pack_propagate(False)

        hero_image = self.load_image("hero.jpg", (500, 195))

        if hero_image:
            image_label = tk.Label(hero, image=hero_image, bg=DARK_BLUE)
            image_label.place(relx=1, rely=0, relheight=1, anchor="ne")

        tk.Label(
            hero,
            text="Your Next Adventure\nStarts Here!",
            bg=DARK_BLUE,
            fg=WHITE,
            font=("Arial", 25, "bold"),
            justify="left"
        ).pack(anchor="w", padx=22, pady=(28, 5))

        tk.Label(
            hero,
            text="Explore. Plan. Travel.",
            bg=DARK_BLUE,
            fg=WHITE,
            font=("Arial", 14)
        ).pack(anchor="w", padx=22)

        tk.Button(
            hero,
            text="Browse Destinations →",
            command=self.show_destinations,
            bg=TEAL,
            fg=NAVY,
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(anchor="w", padx=22, pady=12)

        # Popular destinations heading
        heading = tk.Frame(center, bg=BACKGROUND)
        heading.pack(fill="x", pady=(0, 10))

        tk.Label(
            heading,
            text="📍 Popular Destinations",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 16, "bold")
        ).pack(side="left")

        tk.Button(
            heading,
            text="View All →",
            command=self.show_destinations,
            bg=BACKGROUND,
            fg=TEAL,
            relief="flat",
            cursor="hand2"
        ).pack(side="right")

        # Travel option buttons for the current trip
        if self.current_trip:
            options_bar = tk.Frame(center, bg=BACKGROUND)
            options_bar.pack(fill="x", pady=(0, 10))

            tk.Label(
                options_bar,
                text=f"Planning: {self.current_trip['destination']}",
                bg=BACKGROUND,
                fg=NAVY,
                font=("Arial", 10, "bold")
            ).pack(side="left", padx=(0, 8))

            for label, category in [
                ("Hotels", "hotels"),
                ("Restaurants", "restaurants"),
                ("Attractions", "attractions"),
                ("Pet Hotels", "pet_hotels")
            ]:
                tk.Button(
                    options_bar,
                    text=label,
                    command=lambda selected=category: self.show_options(selected),
                    bg=WHITE,
                    fg=NAVY,
                    relief="solid",
                    bd=1,
                    padx=8,
                    pady=5,
                    cursor="hand2"
                ).pack(side="left", padx=3)

        # Destination card grid
        cards_frame = tk.Frame(center, bg=BACKGROUND)
        cards_frame.pack(fill="both", expand=True)

        destinations = list(city_data.keys())

        for index, city in enumerate(destinations):
            row = index // 5
            column = index % 5

            card = tk.Frame(
                cards_frame,
                bg=WHITE,
                relief="solid",
                bd=1
            )
            card.grid(
                row=row,
                column=column,
                padx=4,
                pady=5,
                sticky="nsew"
            )

            cards_frame.grid_columnconfigure(column, weight=1)
            cards_frame.grid_rowconfigure(row, weight=1)

            filename = city.lower().replace(" ", "-").replace(".", "") + ".jpg"
            photo = self.load_image(filename, (125, 68))

            if photo:
                picture = tk.Label(card, image=photo, bg=WHITE)
                picture.pack(fill="x")
            else:
                picture = tk.Label(
                    card,
                    text="✈",
                    bg=LIGHT_TEAL,
                    fg=TEAL,
                    font=("Arial", 25),
                    height=2
                )
                picture.pack(fill="x")

            tk.Button(
                card,
                text=city,
                command=lambda selected=city: self.select_destination(selected),
                bg=WHITE,
                fg=NAVY,
                relief="flat",
                font=("Arial", 9, "bold"),
                wraplength=125,
                cursor="hand2"
            ).pack(fill="x", pady=6)

        # Right-side panels
        self.build_budget_panel(right)
        self.build_pet_panel(right)
        self.build_saved_panel(right)

    # -----------------------------
    # BUDGET PANEL
    # -----------------------------

    def build_budget_panel(self, parent):
        panel = tk.Frame(parent, bg=WHITE, bd=1, relief="solid")
        panel.pack(fill="x", pady=(0, 12))

        tk.Label(
            panel,
            text="▦  Trip Budget",
            bg=NAVY,
            fg=WHITE,
            font=("Arial", 13, "bold"),
            pady=12
        ).pack(fill="x")

        if self.current_trip:
            expenses = calculate_trip_cost(self.current_trip)

            rows = [
                ("Hotels", expenses["hotel_cost"]),
                ("Restaurants", expenses["restaurant_cost"]),
                ("Attractions", expenses["attraction_cost"]),
                ("Pet Hotels", expenses["pet_hotel_cost"])
            ]

            total = expenses["total_cost"]
            budget = self.current_trip["budget"]
        else:
            rows = [
                ("Hotels", 0),
                ("Restaurants", 0),
                ("Attractions", 0),
                ("Pet Hotels", 0)
            ]
            total = 0
            budget = 0

        for name, amount in rows:
            row = tk.Frame(panel, bg=WHITE)
            row.pack(fill="x", padx=12, pady=7)

            tk.Label(
                row,
                text=name,
                bg=WHITE,
                fg=TEXT
            ).pack(side="left")

            tk.Label(
                row,
                text=f"${amount:,.2f}",
                bg=WHITE,
                fg=NAVY,
                font=("Arial", 10, "bold")
            ).pack(side="right")

        tk.Label(
            panel,
            text=f"Total Expenses: ${total:,.2f}",
            bg=WHITE,
            fg=TEAL,
            font=("Arial", 14, "bold"),
            pady=12
        ).pack(fill="x")

        tk.Label(
            panel,
            text=f"Trip Budget: ${budget:,.2f}",
            bg=WHITE,
            fg=MUTED
        ).pack(pady=(0, 10))

        tk.Button(
            panel,
            text="Adjust Budget",
            command=self.show_budget,
            bg=LIGHT_TEAL,
            fg=NAVY,
            relief="flat",
            pady=9,
            cursor="hand2"
        ).pack(fill="x", padx=12, pady=(0, 12))

    # -----------------------------
    # PET-FRIENDLY PANEL
    # -----------------------------

    def build_pet_panel(self, parent):
        panel = tk.Frame(parent, bg=LIGHT_TEAL, bd=1, relief="solid")
        panel.pack(fill="x", pady=(0, 12))

        photo = self.load_image("pet-friendly.jpg", (255, 95))

        if photo:
            tk.Label(panel, image=photo, bg=LIGHT_TEAL).pack(fill="x")

        tk.Label(
            panel,
            text="🐾 Pet-Friendly Hotels",
            bg=LIGHT_TEAL,
            fg=NAVY,
            font=("Arial", 12, "bold"),
            pady=8
        ).pack()

        tk.Label(
            panel,
            text="Bring your furry friends\non your next trip!",
            bg=LIGHT_TEAL,
            fg=TEXT,
            font=("Arial", 10)
        ).pack(pady=4)

        tk.Button(
            panel,
            text="Find Pet-Friendly Options →",
            command=lambda: self.show_options("pet_hotels"),
            bg=NAVY,
            fg=WHITE,
            relief="flat",
            pady=8,
            cursor="hand2"
        ).pack(fill="x", padx=12, pady=10)

    # -----------------------------
    # SAVED TRIPS PANEL
    # -----------------------------

    def build_saved_panel(self, parent):
        panel = tk.Frame(parent, bg=WHITE, bd=1, relief="solid")
        panel.pack(fill="x")

        tk.Label(
            panel,
            text="▮  Your Saved Trips",
            bg=NAVY,
            fg=WHITE,
            font=("Arial", 12, "bold"),
            pady=11
        ).pack(fill="x")

        if not self.saved_trips:
            tk.Label(
                panel,
                text="No saved trips yet.",
                bg=WHITE,
                fg=MUTED,
                pady=15
            ).pack()
        else:
            for trip in self.saved_trips[-2:]:
                tk.Label(
                    panel,
                    text=trip["destination"],
                    bg=WHITE,
                    fg=NAVY,
                    font=("Arial", 10, "bold")
                ).pack(anchor="w", padx=12, pady=(10, 0))

                tk.Label(
                    panel,
                    text=f"{trip['start_date']} to {trip['end_date']}",
                    bg=WHITE,
                    fg=MUTED,
                    font=("Arial", 8)
                ).pack(anchor="w", padx=12, pady=(0, 5))

        tk.Button(
            panel,
            text="View All Trips →",
            command=self.show_saved_trips,
            bg=WHITE,
            fg=TEAL,
            relief="flat",
            cursor="hand2"
        ).pack(anchor="e", padx=10, pady=8)

    # -----------------------------
    # DESTINATIONS PAGE
    # -----------------------------

    def show_destinations(self):
        self.clear_content()

        tk.Label(
            self.content,
            text="Browse Destinations",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 22, "bold")
        ).pack(anchor="w", pady=12)

        for city, information in city_data.items():
            row = tk.Frame(self.content, bg=WHITE, bd=1, relief="solid")
            row.pack(fill="x", pady=4)

            tk.Label(
                row,
                text=f"{city}, {information['state']}",
                bg=WHITE,
                fg=NAVY,
                font=("Arial", 11, "bold"),
                width=35,
                anchor="w",
                padx=12,
                pady=10
            ).pack(side="left")

            tk.Button(
                row,
                text="Plan This Trip",
                command=lambda selected=city: self.select_destination(selected),
                bg=TEAL,
                fg=WHITE,
                relief="flat",
                padx=12,
                cursor="hand2"
            ).pack(side="right", padx=12)

    def search_destinations(self, event=None):
        search_text = self.search_entry.get().strip().lower()

        self.show_destinations()

        for widget in self.content.winfo_children()[1:]:
            text = str(widget.winfo_children()[0].cget("text")).lower()

            if search_text and search_text not in text:
                widget.pack_forget()

    # -----------------------------
    # CREATE A TRIP
    # -----------------------------

    def select_destination(self, city):
        self.create_trip_window(city)

    def create_trip_window(self, selected_city=None):
        window = tk.Toplevel(self.root)
        window.title("Create a New Trip")
        window.geometry("420x550")
        window.configure(bg=BACKGROUND)
        window.grab_set()

        tk.Label(
            window,
            text="Plan Your Trip",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        fields = {}

        def add_field(label, default=""):
            tk.Label(
                window,
                text=label,
                bg=BACKGROUND,
                fg=TEXT
            ).pack(anchor="w", padx=35, pady=(7, 2))

            entry = tk.Entry(window, font=("Arial", 11))
            entry.pack(fill="x", padx=35, ipady=5)

            if default:
                entry.insert(0, default)

            fields[label] = entry

        tk.Label(
            window,
            text="Destination",
            bg=BACKGROUND,
            fg=TEXT
        ).pack(anchor="w", padx=35, pady=(5, 2))

        destination_box = ttk.Combobox(
            window,
            values=list(city_data.keys()),
            state="readonly"
        )
        destination_box.pack(fill="x", padx=35, ipady=4)

        if selected_city:
            destination_box.set(selected_city)

        add_field("Start Date (YYYY-MM-DD)")
        add_field("End Date (YYYY-MM-DD)")
        add_field("Number of Travelers", "1")
        add_field("Number of Pets", "0")
        add_field("Total Budget", "1000")

        def create():
            from datetime import datetime

            city = destination_box.get()

            if not city:
                messagebox.showerror("Missing Information", "Choose a destination.")
                return

            try:
                start_date = fields["Start Date (YYYY-MM-DD)"].get().strip()
                end_date = fields["End Date (YYYY-MM-DD)"].get().strip()

                start = datetime.strptime(start_date, "%Y-%m-%d")
                end = datetime.strptime(end_date, "%Y-%m-%d")

                travelers = int(fields["Number of Travelers"].get())
                pets = int(fields["Number of Pets"].get())
                budget = float(fields["Total Budget"].get())

                if end <= start or travelers <= 0 or pets < 0 or budget < 0:
                    raise ValueError

                self.current_trip = {
                    "destination": city,
                    "state": city_data[city]["state"],
                    "start_date": start_date,
                    "end_date": end_date,
                    "travelers": travelers,
                    "pets": pets,
                    "budget": budget,
                    "selections": {
                        "hotels": [],
                        "restaurants": [],
                        "attractions": [],
                        "pet_hotels": []
                    }
                }

                messagebox.showinfo("TravelMate", "Your trip has been created!")
                window.destroy()
                self.show_home()

            except ValueError:
                messagebox.showerror(
                    "Invalid Information",
                    "Check your dates, traveler counts, pet counts, and budget."
                )

        tk.Button(
            window,
            text="Create Trip",
            command=create,
            bg=TEAL,
            fg=WHITE,
            relief="flat",
            font=("Arial", 11, "bold"),
            pady=10
        ).pack(fill="x", padx=35, pady=20)

    # -----------------------------
    # BROWSE TRAVEL OPTIONS
    # -----------------------------

   
    def show_options(self, category=None):
        if not self.current_trip:
            messagebox.showinfo(
                "Create a Trip First",
                "Please create a trip before selecting travel options."
            )
            self.create_trip_window()
            return

        if category is None:
            category = "hotels"

        if category == "pet_hotels" and self.current_trip["pets"] == 0:
            messagebox.showinfo(
                "No Pets Added",
                "Add a pet to your trip before selecting pet hotels."
            )
            return

        options_by_category = {
            "hotels": hotels,
            "restaurants": restaurants,
            "attractions": attractions,
            "pet_hotels": pet_hotels
        }

        matching = [
            option for option in options_by_category[category]
            if option["destination"] == self.current_trip["destination"]
        ]

        window = tk.Toplevel(self.root)
        window.title("Manage Travel Options")
        window.geometry("750x600")
        window.configure(bg=BACKGROUND)

        tk.Label(
            window,
            text=f"{category.replace('_', ' ').title()} in "
                 f"{self.current_trip['destination']}",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 17, "bold")
        ).pack(pady=15)

        # Available options
        tk.Label(
            window,
            text="Available Options",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 12, "bold")
        ).pack(anchor="w", padx=20)

        available_list = tk.Listbox(
            window,
            font=("Arial", 11),
            height=9,
            selectmode=tk.SINGLE
        )
        available_list.pack(fill="both", expand=True, padx=20, pady=8)

        for option in matching:
            available_list.insert(
                tk.END,
                f"{option['name']} - ${option['price']:.2f}"
            )

        # Currently selected options
        tk.Label(
            window,
            text="Your Selected Options",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 12, "bold")
        ).pack(anchor="w", padx=20, pady=(10, 0))

        selected_list = tk.Listbox(
            window,
            font=("Arial", 11),
            height=6,
            selectmode=tk.SINGLE
        )
        selected_list.pack(fill="both", expand=True, padx=20, pady=8)

        def refresh_selected():
            selected_list.delete(0, tk.END)

            selections = self.current_trip["selections"].get(category, [])

            for option in selections:
                selected_list.insert(
                    tk.END,
                    f"{option['name']} - ${option['price']:.2f}"
                )

        refresh_selected()

        # Add option
        def add_selected():
            selection = available_list.curselection()

            if not selection:
                messagebox.showwarning(
                    "Choose an Option",
                    "Select an available option first."
                )
                return

            option = matching[selection[0]]

            quantity = self.current_trip["pets"] if category == "pet_hotels" else 1

            add_option_to_trip(
                self.current_trip,
                category,
                option,
                quantity
            )

            refresh_selected()
            messagebox.showinfo(
                "TravelMate",
                f"{option['name']} was added to your trip."
            )

            self.show_home()

        # Remove option
        def remove_selected():
            selection = selected_list.curselection()

            if not selection:
                messagebox.showwarning(
                    "Choose an Option",
                    "Select an option from Your Selected Options first."
                )
                return

            index = selection[0]
            option = self.current_trip["selections"][category][index]

            confirm = messagebox.askyesno(
                "Remove Option",
                f"Are you sure you want to remove {option['name']}?"
            )

            if confirm:
                self.current_trip["selections"][category].pop(index)
                refresh_selected()

                messagebox.showinfo(
                    "TravelMate",
                    f"{option['name']} was removed from your trip."
                )

                self.show_home()

        # Buttons
        button_frame = tk.Frame(window, bg=BACKGROUND)
        button_frame.pack(fill="x", padx=20, pady=15)

        tk.Button(
            button_frame,
            text="Add Selected Option +",
            command=add_selected,
            bg=TEAL,
            fg=WHITE,
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=10
        ).pack(side="left", expand=True, fill="x", padx=5)

        tk.Button(
            button_frame,
            text="Remove Selected Option -",
            command=remove_selected,
            bg="#D9534F",
            fg=WHITE,
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=10
        ).pack(side="left", expand=True, fill="x", padx=5)

        tk.Button(
            button_frame,
            text="Close",
            command=window.destroy,
            bg=NAVY,
            fg=WHITE,
            relief="flat",
            padx=15,
            pady=10
        ).pack(side="left", expand=True, fill="x", padx=5)

    # -----------------------------
    # BUDGET PAGE
    # -----------------------------

    def show_budget(self):
        self.clear_content()

        tk.Label(
            self.content,
            text="Trip Budget Calculator",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 22, "bold")
        ).pack(anchor="w", pady=15)

        if not self.current_trip:
            tk.Label(
                self.content,
                text="Create a trip to view and calculate your budget.",
                bg=BACKGROUND,
                fg=MUTED,
                font=("Arial", 12)
            ).pack(anchor="w", pady=10)

            tk.Button(
                self.content,
                text="Create a Trip",
                command=self.create_trip_window,
                bg=TEAL,
                fg=WHITE,
                relief="flat",
                padx=15,
                pady=10
            ).pack(anchor="w")

            return

        expenses = calculate_trip_cost(self.current_trip)

        details = [
            ("Hotels", expenses["hotel_cost"]),
            ("Restaurants", expenses["restaurant_cost"]),
            ("Attractions", expenses["attraction_cost"]),
            ("Pet Hotels", expenses["pet_hotel_cost"]),
            ("Total Expenses", expenses["total_cost"]),
            ("Remaining Budget", expenses["remaining_budget"])
        ]

        panel = tk.Frame(self.content, bg=WHITE, padx=25, pady=20)
        panel.pack(fill="x", pady=10)

        tk.Label(
            panel,
            text=f"{self.current_trip['destination']}, {self.current_trip['state']}",
            bg=WHITE,
            fg=NAVY,
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=10)

        tk.Label(
            panel,
            text=f"Total Trip Budget: ${self.current_trip['budget']:,.2f}",
            bg=WHITE,
            fg=TEAL,
            font=("Arial", 14, "bold")
        ).pack(anchor="w", pady=8)

        for label, amount in details:
            tk.Label(
                panel,
                text=f"{label}: ${amount:,.2f}",
                bg=WHITE,
                fg=TEXT,
                font=("Arial", 12)
            ).pack(anchor="w", pady=6)

        if expenses["remaining_budget"] < 0:
            status = "Your trip is over budget."
        else:
            status = "Your trip is currently within budget."

        tk.Label(
            panel,
            text=status,
            bg=WHITE,
            fg=TEAL if expenses["remaining_budget"] >= 0 else "#C0392B",
            font=("Arial", 12, "bold")
        ).pack(anchor="w", pady=12)

        tk.Button(
            self.content,
            text="Save Current Trip",
            command=self.save_current_trip,
            bg=TEAL,
            fg=WHITE,
            relief="flat",
            padx=15,
            pady=10
        ).pack(anchor="w", pady=10)

    # -----------------------------
    # SAVED TRIPS PAGE
    # -----------------------------

    def save_current_trip(self):
        if not self.current_trip:
            messagebox.showwarning("No Trip", "Create a trip first.")
            return

        self.saved_trips.append(self.current_trip.copy())
        self.save_trips()

        messagebox.showinfo("TravelMate", "Your trip has been saved!")
        self.show_home()

    def show_saved_trips(self):
        self.clear_content()

        tk.Label(
            self.content,
            text="My Saved Trips",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 22, "bold")
        ).pack(anchor="w", pady=15)

        if not self.saved_trips:
            tk.Label(
                self.content,
                text="You have not saved any trips yet.",
                bg=BACKGROUND,
                fg=MUTED
            ).pack(anchor="w")
            return

        for index, trip in enumerate(self.saved_trips):
            card = tk.Frame(self.content, bg=WHITE, padx=15, pady=12)
            card.pack(fill="x", pady=6)

            tk.Label(
                card,
                text=f"{trip['destination']}, {trip['state']}",
                bg=WHITE,
                fg=NAVY,
                font=("Arial", 13, "bold")
            ).pack(anchor="w")

            tk.Label(
                card,
                text=f"{trip['start_date']} to {trip['end_date']}",
                bg=WHITE,
                fg=MUTED
            ).pack(anchor="w", pady=4)

            tk.Button(
                card,
                text="Open Trip",
                command=lambda selected=trip: self.open_saved_trip(selected),
                bg=TEAL,
                fg=WHITE,
                relief="flat"
            ).pack(anchor="e")

    def open_saved_trip(self, trip):
        self.current_trip = trip
        self.show_budget()

    # -----------------------------
    # SETTINGS PAGE
    # -----------------------------

    def show_settings(self):
        self.clear_content()

        tk.Label(
            self.content,
            text="Settings",
            bg=BACKGROUND,
            fg=NAVY,
            font=("Arial", 22, "bold")
        ).pack(anchor="w", pady=15)

        tk.Label(
            self.content,
            text="Welcome to TravelMate!\n\n"
                 "Plan smarter. Travel farther.\n"
                 "Your travel information is saved locally.",
            bg=BACKGROUND,
            fg=TEXT,
            font=("Arial", 12),
            justify="left"
        ).pack(anchor="w", pady=10)


# -----------------------------
# START THE APPLICATION
# -----------------------------

def run_app():
    root = tk.Tk()
    app = TravelMateApp(root)
    root.mainloop()


if __name__ == "__main__":
    run_app()
