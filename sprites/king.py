from typing import Any

import pygame as pg
from sprites.piece import Piece


class King(Piece):
    def __init__(
        self,
        *groups: pg.sprite.AbstractGroup[Any],
        image_file: str = "",
        file: int = 1,
        rank: int = 1,
        is_playing_white: bool = False,
    ) -> None:
        super().__init__(
            *groups,
            image_file=image_file,
            file=file,
            rank=rank,
            is_playing_white=is_playing_white,
        )
        self.is_playing_white = is_playing_white
        self.first_move = True

    def move(self, move_file: int, move_rank: int, is_playing_white: bool) -> None:
        if self.first_move:
            self.first_move = False
        super().move(move_file, move_rank, is_playing_white)

    def allowed_move(self, move_file: int, move_rank: int) -> bool:
        return (
            abs(move_file - self.file) <= 1
            and abs(move_rank - self.rank) <= 1
            or self.first_move
            and abs(move_file - self.file) == 2
        )

    def allowed_take(self, move_file: int, move_rank: int) -> bool:
            return self.allowed_move(move_file, move_rank)