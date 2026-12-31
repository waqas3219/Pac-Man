"""Type information for the assigned maze generator 2.1.0 API."""

class MazeGenerator:
    maze: list[list[int]]

    def __init__(
        self,
        size: tuple[int, int] = ...,
        perfect: bool = ...,
        entry_cell: tuple[int, int] = ...,
        exit_cell: tuple[int, int] = ...,
        seed: int = ...,
    ) -> None: ...
