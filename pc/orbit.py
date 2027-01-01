"""3D orbit and ground track of the simulated satellite."""

import math

import numpy as np
from matplotlib.figure import Figure

from pc.charts import embed

EARTH_RADIUS_M = 6371000
ORBIT_POSITIONS = 50


def latitude_longitude(x, y, z):
    """Return the degrees of the point of the Earth under a position."""
    radius = math.sqrt(x * x + y * y + z * z)
    if radius == 0:
        return 0, 0
    return math.degrees(math.asin(z / radius)), math.degrees(math.atan2(y, x))


def ground_track(positions):
    """Return the longitudes and latitudes of the line on the map.

    A NaN cuts the line at the 180 degree meridian, or it would cross the whole map.
    """
    longitudes, latitudes = [], []
    for position in positions:
        latitude, longitude = latitude_longitude(*position)
        if longitudes and abs(longitude - longitudes[-1]) > 180:
            longitudes.append(math.nan)
            latitudes.append(math.nan)
        longitudes.append(longitude)
        latitudes.append(latitude)
    return longitudes, latitudes


class OrbitChart:
    def __init__(self, frame):
        figure = Figure(figsize=(6, 6), dpi=100)
        self.axes = figure.add_subplot(111, projection="3d")
        self.axes.set(xlabel="X (m)", ylabel="Y (m)", zlabel="Z (m)")
        self.axes.set_title("Órbita Satelital 3D")
        self.draw_earth()
        limit = EARTH_RADIUS_M * 1.5
        self.axes.set(xlim=(-limit, limit), ylim=(-limit, limit), zlim=(-limit, limit))
        self.axes.set_box_aspect([1, 1, 1])
        self.path, = self.axes.plot([], [], [], "b-", linewidth=2, label="Órbita")
        self.satellite, = self.axes.plot([], [], [], "ro", markersize=7, label="Posición")
        self.axes.legend()
        self.axes.view_init(elev=30, azim=45)
        self.canvas = embed(figure, frame)

    def draw_earth(self):
        longitude = np.linspace(0, 2 * np.pi, 30)
        colatitude = np.linspace(0, np.pi, 30)
        self.axes.plot_wireframe(
            EARTH_RADIUS_M * np.outer(np.cos(longitude), np.sin(colatitude)),
            EARTH_RADIUS_M * np.outer(np.sin(longitude), np.sin(colatitude)),
            EARTH_RADIUS_M * np.outer(np.ones(30), np.cos(colatitude)),
            color="orange", alpha=0.3, rstride=2, cstride=2,
        )
        equator = np.linspace(0, 2 * np.pi, 100)
        self.axes.plot(
            EARTH_RADIUS_M * np.cos(equator), EARTH_RADIUS_M * np.sin(equator), 0,
            "g--", linewidth=1.5, label="Ecuador",
        )

    def draw(self, positions):
        if not positions:
            return
        xs, ys, zs = zip(*list(positions)[-ORBIT_POSITIONS:])
        self.path.set_data_3d(xs, ys, zs)
        self.satellite.set_data_3d(xs[-1:], ys[-1:], zs[-1:])
        self.canvas.draw_idle()


class GroundTrack:
    def __init__(self, frame):
        # Cartopy loads slowly and only the map needs it.
        import cartopy.crs as ccrs
        import cartopy.feature as cfeature

        figure = Figure(figsize=(6, 6), dpi=100)
        plate = ccrs.PlateCarree()
        self.axes = figure.add_subplot(111, projection=plate)
        self.axes.add_feature(cfeature.LAND, facecolor="orange")
        self.axes.add_feature(cfeature.OCEAN, facecolor="cyan")
        self.axes.add_feature(cfeature.COASTLINE, linewidth=0.5)
        self.axes.add_feature(cfeature.BORDERS, linestyle=":", linewidth=0.5)
        self.axes.set_global()
        self.axes.set_title("Trayectoria del Satélite (Ground Track)")
        self.path, = self.axes.plot([], [], color="blue", linewidth=2, transform=plate)
        self.satellite, = self.axes.plot([], [], "ro", markersize=7, zorder=10, transform=plate)
        self.canvas = embed(figure, frame)

    def draw(self, positions):
        if not positions:
            return
        longitudes, latitudes = ground_track(positions)
        self.path.set_data(longitudes, latitudes)
        self.satellite.set_data(longitudes[-1:], latitudes[-1:])
        self.canvas.draw_idle()
