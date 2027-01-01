"""The window: its buttons, its panels and what each button does."""

import tkinter as tk
from tkinter import filedialog, simpledialog

from pc.charts import ClimateChart, RadarChart
from pc.events import log_event
from pc.languages import TEXTS
from pc.orbit import GroundTrack, OrbitChart
from pc.readings import MEAN, SENSOR_ERROR, Readings

REFRESH_MS = 200
MIN_SERVO_STEP = 3  # degrees, so the slider does not fill the radio with commands
BUTTON_STYLE = {"width": 12, "height": 2, "font": ("Arial", 11, "bold"), "bd": 3}
SMALL_BUTTON_STYLE = {"fg": "white", "font": ("Arial", 9, "bold")}


class Window:
    def __init__(self, link):
        self.link = link
        self.readings = Readings()
        self.climate_chart = None
        self.radar_chart = None
        self.orbit_chart = None
        self.shows_temperature = False
        self.shows_humidity = False
        self.waits_for_mean = False
        self.servo_angle = None
        self.texts = {}  # widgets that change with the language, by text name

        self.root = tk.Tk()
        self.root.geometry("1800x800")
        self.root.rowconfigure(list(range(6)), weight=1)
        self.root.columnconfigure(list(range(7)), weight=1)
        self.add_header()
        self.add_buttons()
        self.add_charts()
        self.add_limit_panel()
        self.add_note_panel()
        self.set_language("es")

    def run(self):
        self.refresh()
        self.root.mainloop()

    def add_header(self):
        self.texts["version"] = tk.Label(self.root, font=("Times New Roman", 20, "bold"))
        self.texts["version"].grid(row=0, column=0, columnspan=7, sticky="nsew")
        language = tk.StringVar(value="es")
        menu = tk.OptionMenu(self.root, language, *TEXTS, command=self.set_language)
        menu.grid(row=1, column=0, columnspan=2, sticky="w", padx=5, pady=5)

    def add_buttons(self):
        buttons = [
            ("temperature", 2, 0, "blue", self.start_temperature),
            ("stop_temperature", 3, 0, "blue", self.stop_temperature),
            ("humidity", 2, 1, "red", self.start_humidity),
            ("stop_humidity", 3, 1, "red", self.stop_humidity),
            ("radar", 2, 2, "green", self.start_radar),
            ("manual_radar", 2, 3, "green", self.open_servo_control),
            ("stop_radar", 2, 4, "green", self.stop_radar),
            ("resume_radar", 2, 5, "green", self.resume_radar),
            ("orbit", 5, 0, "orange", lambda: self.show_orbit(OrbitChart)),
            ("map", 5, 1, "orange", self.show_map),
            ("orbit_interval", 5, 2, "purple", self.ask_orbit_interval),
            ("open_log", 5, 3, "gray", self.open_log),
            ("mean", 5, 4, "steelblue", self.ask_mean),
        ]
        for name, row, column, color, command in buttons:
            button = tk.Button(self.root, bg=color, fg="white", command=command, **BUTTON_STYLE)
            button.grid(row=row, column=column, sticky="nsew")
            self.texts[name] = button

    def add_charts(self):
        self.climate_frame = self.add_frame(row=4, column=0, columnspan=3)
        self.radar_frame = self.add_frame(row=4, column=3, columnspan=2)
        self.orbit_frame = self.add_frame(row=4, column=5, columnspan=2)

    def add_frame(self, **position):
        frame = tk.Frame(self.root, bd=2, relief="groove")
        frame.grid(sticky="nsew", padx=5, pady=5, **position)
        return frame

    def add_limit_panel(self):
        frame = self.add_frame(row=3, column=2, columnspan=2)
        self.limit_entry = self.add_entry(frame, "limit", "set", "red", 5, self.set_limit)
        self.limit_entry.insert(0, "30")

    def add_note_panel(self):
        frame = self.add_frame(row=3, column=4, columnspan=3)
        self.note_entry = self.add_entry(frame, "note", "save", "purple", 30, self.save_note)

    def add_entry(self, frame, label_name, button_name, color, width, command):
        """Add a label, a text box and a button that runs the command, as Enter does."""
        label = tk.Label(frame, font=("Arial", 10, "bold"))
        entry = tk.Entry(frame, width=width, font=("Arial", 11))
        button = tk.Button(frame, bg=color, command=command, **SMALL_BUTTON_STYLE)
        entry.bind("<Return>", lambda event: command())
        for widget in (label, entry, button):
            widget.pack(side="left", padx=5)
        self.texts[label_name] = label
        self.texts[button_name] = button
        return entry

    def set_language(self, language):
        self.root.title(TEXTS[language]["title"])
        for name, widget in self.texts.items():
            widget.config(text=TEXTS[language][name])

    def refresh(self):
        """Read what arrived and redraw the open charts."""
        lines = self.link.lines()
        for line in lines:
            self.receive(line)
        if lines:
            self.draw_charts()
        self.root.after(REFRESH_MS, self.refresh)

    def receive(self, line):
        if line == SENSOR_ERROR:
            log_event(303)
            return
        fields = self.readings.add(line)
        if MEAN in fields and self.waits_for_mean:
            self.waits_for_mean = False
            self.show_mean(fields[MEAN])

    def draw_charts(self):
        if self.shows_temperature:
            self.climate_chart.draw_temperature(self.readings.temperatures)
        if self.shows_humidity:
            self.climate_chart.draw_humidity(self.readings.humidities)
        if self.radar_chart:
            self.radar_chart.draw(self.readings.echoes)
        if self.orbit_chart:
            self.orbit_chart.draw(self.readings.positions)

    def open_climate_chart(self):
        if self.climate_chart is None:
            self.climate_chart = ClimateChart(self.climate_frame)

    def start_temperature(self):
        self.open_climate_chart()
        self.shows_temperature = True
        self.link.send("R1")
        log_event(204)

    def stop_temperature(self):
        self.shows_temperature = False
        self.link.send("S1")
        log_event(201)

    def start_humidity(self):
        self.open_climate_chart()
        self.shows_humidity = True
        self.link.send("R2")
        log_event(205)

    def stop_humidity(self):
        self.shows_humidity = False
        self.link.send("S2")
        log_event(202)

    def start_radar(self):
        if self.radar_chart is None:
            self.radar_chart = RadarChart(self.radar_frame)
        self.link.send_important("R3")
        log_event(206)

    def stop_radar(self):
        self.link.send_important("RS")
        log_event(213)

    def resume_radar(self):
        self.link.send("RR")
        log_event(214)

    def open_servo_control(self):
        window = tk.Toplevel(self.root)
        window.title("Control Motor")
        tk.Label(window, text="Mover Motor", font=("Arial", 14)).pack(pady=10)
        slider = tk.Scale(
            window, from_=-90, to=90, orient="horizontal", length=300, command=self.move_servo
        )
        slider.pack(pady=20)
        log_event(207)

    def move_servo(self, value):
        """Send the slider position, from -90 to 90, as a servo angle from 0 to 180."""
        angle = 90 + int(float(value))
        if self.servo_angle is None or abs(angle - self.servo_angle) >= MIN_SERVO_STEP:
            self.servo_angle = angle
            self.link.send(f"RM:{angle}")

    def show_orbit(self, chart):
        """Show the 3D orbit or the map. They share the same place in the window."""
        if isinstance(self.orbit_chart, chart):
            return
        for widget in self.orbit_frame.winfo_children():
            widget.destroy()
        self.orbit_chart = None
        self.orbit_chart = chart(self.orbit_frame)
        self.orbit_chart.draw(self.readings.positions)

    def show_map(self):
        try:
            self.show_orbit(GroundTrack)
        except ImportError:
            print("The map needs cartopy: pip install cartopy")

    def ask_orbit_interval(self):
        interval = simpledialog.askinteger(
            "Frecuencia Orbita",
            "Introduce el tiempo (ms) entre actualizaciones de órbita:\n(Ej: 1000 = 1 segundo)",
            parent=self.root, minvalue=50, maxvalue=10000,
        )
        if interval is not None:
            self.link.send(f"FREQ:{interval}")
            log_event(212, f"{interval} ms")

    def set_limit(self):
        text = self.limit_entry.get().strip().replace(",", ".")
        try:
            float(text)
        except ValueError:
            print("The temperature limit must be a number")
            return
        self.link.send(f"MAXT:{text}")
        log_event(215, f"{text} ºC")

    def save_note(self):
        note = self.note_entry.get().strip()
        if note:
            log_event(401, note)
            self.note_entry.delete(0, "end")

    def ask_mean(self):
        """Show the next mean. The satellite sends it in every message."""
        self.waits_for_mean = True
        log_event(406)

    def show_mean(self, mean):
        window = tk.Toplevel(self.root)
        window.title("Media de Temperatura")
        window.geometry("250x120")
        tk.Label(window, text="Media Temperatura (ºC)", font=("Arial", 12, "bold")).pack(pady=10)
        tk.Label(window, text=f"{mean:.2f} ºC", font=("Arial", 14), fg="blue").pack(pady=5)
        tk.Button(window, text="Cerrar", command=window.destroy).pack(pady=5)

    def open_log(self):
        path = filedialog.askopenfilename(
            title="Abrir fichero de eventos",
            filetypes=(("Eventos", "*.log"), ("Texto", "*.txt"), ("Todos los archivos", "*.*")),
        )
        if not path:
            return
        with open(path, encoding="utf-8", errors="ignore") as file:
            content = file.read()
        window = tk.Toplevel(self.root)
        window.title(path)
        window.geometry("900x500")
        text = tk.Text(window, wrap="none")
        scrollbar = tk.Scrollbar(window, command=text.yview)
        text.config(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        text.pack(fill="both", expand=True)
        text.insert("1.0", content)
        text.config(state="disabled")
