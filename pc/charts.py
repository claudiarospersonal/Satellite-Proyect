"""Temperature, humidity and radar charts."""

import math

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

SHOWN_READINGS = 50
MEAN_READINGS = 10


def embed(figure, frame):
    """Put a figure inside a frame of the window and return its canvas."""
    canvas = FigureCanvasTkAgg(figure, master=frame)
    canvas.get_tk_widget().pack(fill="both", expand=True)
    return canvas


class ClimateChart:
    def __init__(self, frame):
        figure = Figure(figsize=(8, 4), dpi=100)
        self.axes = figure.add_subplot(111)
        self.axes.set_xlabel("Últimas lecturas")
        self.axes.set_ylabel("Temperatura (°C) / Humedad (%)")
        self.axes.set_xlim(0, SHOWN_READINGS)
        self.canvas = embed(figure, frame)
        self.lines = {}

    def draw_temperature(self, temperatures):
        values = list(temperatures)
        self.draw_line("TEMPERATURA", "blue", values)
        if len(values) >= MEAN_READINGS:
            mean = sum(values[-MEAN_READINGS:]) / MEAN_READINGS
            self.draw_line("MEDIA 10", "green", [mean] * len(values))

    def draw_humidity(self, humidities):
        self.draw_line("HUMEDAD", "red", list(humidities))

    def draw_line(self, label, color, values):
        if not values:
            return
        if label not in self.lines:
            self.lines[label], = self.axes.plot([], [], color=color, label=label)
            self.axes.legend()
        self.lines[label].set_data(range(len(values)), values)
        shown = [value for line in self.lines.values() for value in line.get_ydata()]
        self.axes.set_ylim(min(shown) - 1, max(shown) + 1)
        self.canvas.draw_idle()


class RadarChart:
    def __init__(self, frame):
        figure = Figure(figsize=(6, 4), dpi=100)
        self.axes = figure.add_subplot(111, polar=True)
        self.axes.set_theta_zero_location("E")
        self.axes.set_theta_direction(-1)
        self.axes.set_title("Radar Ultrasonico")
        self.trace, = self.axes.plot([], [], marker="o", linewidth=2)
        self.last, = self.axes.plot([], [], marker="o", markersize=8)
        self.canvas = embed(figure, frame)

    def draw(self, echoes):
        if not echoes:
            return
        angles = [math.radians(angle) for angle, _ in echoes]
        distances = [distance for _, distance in echoes]
        self.trace.set_data(angles, distances)
        self.last.set_data(angles[-1:], distances[-1:])
        self.axes.set_ylim(0, max(distances) * 1.1 or 1)
        self.canvas.draw_idle()
