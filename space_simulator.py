"""Simple 2D space simulator/emulator.

Run this module directly to launch a small command-line simulation
of a star and two orbiting planets.
"""

from __future__ import annotations

from dataclasses import dataclass
import argparse
import math
from typing import Iterable, List


G = 6.67430e-11  # Gravitational constant


@dataclass
class Vector2:
    x: float
    y: float

    def __add__(self, other: "Vector2") -> "Vector2":
        return Vector2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector2") -> "Vector2":
        return Vector2(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> "Vector2":
        return Vector2(self.x * scalar, self.y * scalar)

    def __truediv__(self, scalar: float) -> "Vector2":
        return Vector2(self.x / scalar, self.y / scalar)

    def magnitude(self) -> float:
        return math.hypot(self.x, self.y)


@dataclass
class Body:
    name: str
    mass: float
    position: Vector2
    velocity: Vector2


class Universe:
    """N-body simulator using a basic Euler integrator."""

    def __init__(self, bodies: Iterable[Body]):
        self.bodies: List[Body] = list(bodies)

    def _acceleration_on(self, target: Body) -> Vector2:
        total = Vector2(0.0, 0.0)
        for source in self.bodies:
            if source is target:
                continue
            displacement = source.position - target.position
            distance = max(displacement.magnitude(), 1.0)
            accel_magnitude = G * source.mass / (distance ** 2)
            total = total + displacement * (accel_magnitude / distance)
        return total

    def step(self, dt_seconds: float) -> None:
        accelerations = {body.name: self._acceleration_on(body) for body in self.bodies}

        for body in self.bodies:
            body.velocity = body.velocity + accelerations[body.name] * dt_seconds

        for body in self.bodies:
            body.position = body.position + body.velocity * dt_seconds

    def snapshot(self) -> str:
        lines = []
        for body in self.bodies:
            lines.append(
                f"{body.name:<8} "
                f"pos=({body.position.x: .3e}, {body.position.y: .3e}) m "
                f"vel=({body.velocity.x: .3e}, {body.velocity.y: .3e}) m/s"
            )
        return "\n".join(lines)


def make_default_universe() -> Universe:
    """Create a default mini solar system for quick experimentation."""
    sun = Body(
        name="Sun",
        mass=1.98847e30,
        position=Vector2(0.0, 0.0),
        velocity=Vector2(0.0, 0.0),
    )
    earth = Body(
        name="Earth",
        mass=5.972e24,
        position=Vector2(1.496e11, 0.0),
        velocity=Vector2(0.0, 29_780.0),
    )
    mars = Body(
        name="Mars",
        mass=6.39e23,
        position=Vector2(2.279e11, 0.0),
        velocity=Vector2(0.0, 24_077.0),
    )
    return Universe([sun, earth, mars])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a tiny space simulator/emulator.")
    parser.add_argument("--steps", type=int, default=10, help="Number of simulation steps.")
    parser.add_argument(
        "--dt",
        type=float,
        default=24 * 3600,
        help="Time step size in seconds (default: one day).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    universe = make_default_universe()

    print("Initial state:")
    print(universe.snapshot())

    for step in range(1, args.steps + 1):
        universe.step(args.dt)
        print(f"\nAfter step {step} (t = {step * args.dt:.0f} s):")
        print(universe.snapshot())


if __name__ == "__main__":
    main()
