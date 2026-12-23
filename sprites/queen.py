from typing import Any

import pygame as pg
from sprites.bishop import Bishop
from sprites.piece import Piece
from sprites.rook import Rook


class Queen(Rook, Bishop):
    def __init__(
        self,
        *groups: pg.sprite.AbstractGroup[Any],
        image_file: str = "",
        file: int = 1,
        rank: int = 1,
        is_playing_white: bool = False,
    ) -> None:
        Piece.__init__(
            self,
            *groups,
            image_file=image_file,
            file=file,
            rank=rank,
            is_playing_white=is_playing_white,
        )

    def allowed_move(self, move_file: int, move_rank: int) -> bool:
        return Rook.allowed_move(self, move_file, move_rank) or Bishop.allowed_move(
            self, move_file, move_rank
        )

    def allowed_take(self, move_file: int, move_rank: int) -> bool:
        return self.allowed_move(move_file, move_rank)