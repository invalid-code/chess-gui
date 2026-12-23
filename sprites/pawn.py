from typing import Any

import pygame as pg
from sprites.piece import Piece


class Pawn(Piece):
    def __init__(
        self,
        *groups: pg.sprite.AbstractGroup[Any],
        image_file: str = "",
        file: int = 1,
        rank: int = 1,
        is_white_piece: bool = False,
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
        self.is_en_passant: bool = False
        self.is_white_piece: bool = is_white_piece
        self.first_move = True

    def move(self, move_file: int, move_rank: int, is_playing_white: bool) -> None:
        if self.first_move:
            self.first_move = False
        super().move(move_file, move_rank, is_playing_white)

    def allowed_move(self, move_file: int, move_rank: int) -> bool:
        return (
            not self.is_white_piece
            and (
                (self.first_move and move_rank == self.rank - 2)
                or move_rank == self.rank - 1
            )
            or (
                self.is_white_piece
                and (
                    (self.first_move and move_rank == self.rank + 2)
                    or move_rank == self.rank + 1
                )
            )
        ) and move_file == self.file

    def allowed_take(self, move_file: int, move_rank: int) -> bool:
        return (
            (self.is_playing_white and move_rank == self.rank + 1)
            or (not self.is_playing_white and move_rank == self.rank - 1)
        ) and (move_file - 1 == self.file or move_file + 1 == self.file)
