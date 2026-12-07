"""Maze generation module"""

import random
from collections import deque
from typing import Optional


class MazeGenerator:
    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8
    ALL_WALLS = NORTH | EAST | SOUTH | WEST

    DIRECTIONS: dict[str, tuple[int, int, int]] = {
        "N": (0, -1, NORTH),
        "E": (1, 0, EAST),
        "S": (0, 1, SOUTH),
        "W": (-1, 0, WEST),
    }

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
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
            self.grid[ay][ax] &= ~self.SOUTH
            self.grid[by][bx] &= ~self.NORTH
        elif dx == 0 and dy == -1:
            self.grid[ay][ax] &= ~self.NORTH
            self.grid[by][bx] &= ~self.SOUTH
        else:
            raise ValueError("Cells are not adjacent")

    def generate(self) -> None:
        """Generate the maze."""
        self._init_grid()
        visited: set[tuple[int, int]] = set()
        stack: list[tuple[int, int]] = []

        start = self.entry
        visited.add(start)
        stack.append(start)

        while stack:
            x, y = stack[-1]
            unvisited = [n for n in self._neighbors(x, y) if n not in visited]
            if unvisited:
                nxt = self.rng.choice(unvisited)
                self._remove_wall((x, y), nxt)
                visited.add(nxt)
                stack.append(nxt)
            else:
                stack.pop()

    def solve(self) -> str:
        """Return shortest path entry -> exit as a string of N/E/S/W."""
        visited: set[tuple[int, int]] = {self.entry}
        queue: deque[tuple[int, int]] = deque([self.entry])
        came_from: dict[tuple[int, int], tuple[tuple[int, int], str]] = {}

        while queue:
            x, y = queue.popleft()
            if (x, y) == self.exit:
                break
            for letter, (dx, dy, bit) in self.DIRECTIONS.items():
                if self.grid[y][x] & bit:  # Wand da -> nicht durchgehen
                    continue
                nxt = (x + dx, y + dy)
                if nxt in visited:
                    continue
                visited.add(nxt)
                came_from[nxt] = ((x, y), letter)
                queue.append(nxt)

        if self.exit not in came_from:
            return ""

        path: list[str] = []
        cell = self.exit
        while cell != self.entry:
            prev, letter = came_from[cell]
            path.append(letter)
            cell = prev
        path.reverse()
        return "".join(path)


a = MazeGenerator(5, 5, (0, 0), (4, 4), seed=42)
b = MazeGenerator(5, 5, (0, 0), (4, 4), seed=42)
a.generate()
b.generate()
assert a.grid == b.grid

gen = MazeGenerator(5, 5, (0, 0), (4, 4), seed=1)
gen.generate()
for row in gen.grid:
    print(row)
assert walls_consistent(gen)
assert all(cell != 15 for row in gen.grid for cell in row)
