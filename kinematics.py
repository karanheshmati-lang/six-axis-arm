"""Forward kinematics for an illustrative six-axis arm. No hardware I/O."""
from math import cos, sin, radians, isclose, isfinite

# Standard DH rows (a in mm, alpha in degrees, d in mm). Example only.
LINKS = [(0, 90, 100), (150, 0, 0), (120, 0, 0),
         (0, 90, 0), (0, -90, 0), (0, 0, 50)]


def pose(angles):
    """Return the base-to-tool transform for six joint angles in degrees."""
    if len(angles) != 6 or not all(map(isfinite, angles)):
        raise ValueError('Expected six finite joint angles')
    t = [[int(i == j) for j in range(4)] for i in range(4)]
    for angle, (a, alpha, d) in zip(angles, LINKS):
        c, s = cos(radians(angle)), sin(radians(angle))
        u, v = cos(radians(alpha)), sin(radians(alpha))
        link = [[c, -s*u, s*v, a*c], [s, c*u, -c*v, a*s],
                [0, v, u, d], [0, 0, 0, 1]]
        t = [[sum(x*y for x, y in zip(row, col)) for col in zip(*link)]
             for row in t]
    return t


def xyz(angles):
    return tuple(row[3] for row in pose(angles)[:3])


if __name__ == '__main__':
    for base, expected in [(0, (270, -50, 100)), (90, (50, 270, 100))]:
        point = xyz([base, 0, 0, 0, 0, 0])
        assert all(isclose(x, y, abs_tol=1e-8) for x, y in zip(point, expected))
        print('Base angle (deg)', base, 'Tool position (mm)', point)
