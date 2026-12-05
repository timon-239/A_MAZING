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
        perfect: bool = False,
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

    def _neighbors(self, x: int, y: int) -> list[tuple[int, int]]:
        """Return valid neighbouring cells of (x, y)."""
        result: list[tuple[int, int]] = []
        for dx, dy in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
            nx = x + dx
            ny = y + dy
            if self.width > nx >= 0 and self.height > ny >= 0:
                result.append((nx, ny))
        return result

    def _remove_wall(self, a: tuple[int, int], b: tuple[int, int]) -> None:
        """Remove the wall between two adjacent cells (both sides)."""
        ax, ay = a
        bx, by = b
        dx = bx - ax
        dy = by - ay
        if dx == 1 and dy == 0:
            self.grid[ay][ax] &= ~self.EAST
            self.grid[by][bx] &= ~self.WEST
        elif dx == -1 and dy == 0:
            self.grid[ay][ax] &= ~self.WEST
            self.grid[by][bx] &= ~self.EAST
        elif dx == 0 and dy == 1:
            self.grid[ay][ax] &= ~self.NORTH
            self.grid[by][bx] &= ~self.SOUTH
        elif dx == 0 and dy == -1:
            self.grid[ay][ax] &= ~self.SOUTH
            self.grid[by][bx] &= ~self.NORTH
        else:
            raise ValueError("Cells are not adjacent")

    def generate(self) -> None:
        """Generate the maze."""
        self._init_grid()

    def solve(self) -> str:
        """Return shortest path entry -> exit as a string of N/E/S/W."""
        # TODO: später
        return ""


gen = MazeGenerator(3, 3, (0, 0), (2, 2), seed=1)
gen._init_grid()
gen._remove_wall((1, 1), (2, 1))  # b liegt östlich von a

print(gen.grid[1][1])  # erwartet: 13  (15 - 2, Ost fehlt)
print(gen.grid[1][2])  # erwartet: 7   (15 - 8, West fehlt)
