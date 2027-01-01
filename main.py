"""Open the ground station interface. Run this on the computer: python main.py"""

from pc.link import Link
from pc.window import Window

GROUND_PORT = "COM7"


def main():
    Window(Link(GROUND_PORT)).run()


if __name__ == "__main__":
    main()
