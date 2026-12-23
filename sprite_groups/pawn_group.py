from typing import TYPE_CHECKING

import pygame as pg

from sprites.pawn import Pawn

if TYPE_CHECKING:
    _PawnGroupBase = pg.sprite.Group[Pawn]
else:
    _PawnGroupBase = pg.sprite.Group

class WhitePawns(_PawnGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        for file in range(1, 9):
            self.add(
                Pawn(
                    self,
                    image_file="assets/w_pawn_png_128px.png",
                    file=file,
                    rank=2 if is_playing_white else 7,
                    is_white_piece=True,
                    is_playing_white=is_playing_white,
                )
            )


class BlackPawns(_PawnGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        for file in range(1, 9):
            self.add(
                Pawn(
                    self,
                    image_file="assets/b_pawn_png_128px.png",
                    file=file,
                    rank=7 if is_playing_white else 2,
                    is_white_piece=False,
                    is_playing_white=is_playing_white,
                )
            )
