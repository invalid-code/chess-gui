from typing import TYPE_CHECKING

import pygame as pg

from sprites.knight import Knight

if TYPE_CHECKING:
    _KnightGroupBase = pg.sprite.Group[Knight]
else:
    _KnightGroupBase = pg.sprite.Group


class WhiteKnights(_KnightGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        for file in [2, 7]:
            self.add(
                Knight(
                    self,
                    image_file="assets/w_knight_png_128px.png",
                    file=file,
                    rank=1 if is_playing_white else 8,
                    is_playing_white=is_playing_white,
                )
            )


class BlackKnights(_KnightGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        for file in [2, 7]:
            self.add(
                Knight(
                    self,
                    image_file="assets/b_knight_png_128px.png",
                    file=file,
                    rank=8 if is_playing_white else 1,
                    is_playing_white=is_playing_white,
                )
            )
