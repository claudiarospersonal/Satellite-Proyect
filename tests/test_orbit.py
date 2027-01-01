import math

import pytest

from pc.orbit import EARTH_RADIUS_M, ground_track, latitude_longitude


@pytest.mark.parametrize(
    "position, expected",
    [
        ((EARTH_RADIUS_M, 0, 0), (0, 0)),
        ((0, EARTH_RADIUS_M, 0), (0, 90)),
        ((0, -EARTH_RADIUS_M, 0), (0, -90)),
        ((0, 0, EARTH_RADIUS_M), (90, 0)),
        ((1, 1, 2**0.5), (45, 45)),
        ((0, 0, 0), (0, 0)),
    ],
)
def test_latitude_and_longitude(position, expected):
    assert latitude_longitude(*position) == pytest.approx(expected)


def test_the_track_is_cut_at_the_edge_of_the_map():
    longitudes, _ = ground_track([(-1, 0.1, 0), (-1, -0.1, 0)])
    assert longitudes[0] > 170
    assert math.isnan(longitudes[1])
    assert longitudes[2] < -170
