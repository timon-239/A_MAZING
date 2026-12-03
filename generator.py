"""Maze generation module"""

import random
from typing import Optional


class MazeGenerator:
    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8
    ALL_WALLS = NORTH | EAST | SOUTH | WEST

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[x, y],
        exit: tuple[x, y],
        perfect: bool,
        seed: Optional[int] = None,
    ) -> None:
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit
        self.perfect = perfect
        self.rng = random.Random(seed)
        self.grid: list[list[int]] = []

    def _init_grid(self) -> None:
        self.grid = [
            [self.ALL_WALLS for _ in range(self.width)]
            for _ in range(self.height)
        ]
