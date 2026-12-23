from typing import TYPE_CHECKING

import pygame as pg

from sprites.rook import Rook

if TYPE_CHECKING:
    _RookGroupBase = pg.sprite.Group[Rook]
else:
    _RookGroupBase = pg.sprite.Group

class WhiteRooks(_RookGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        for file in [1, 8]:
            self.add(
                Rook(
                    self,
                    image_file="assets/w_rook_png_128px.png",
                    file=file,
                    rank=1 if is_playing_white else 8,
                    is_playing_white=is_playing_white,
                )
            )


class BlackRooks(_RookGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        for file in [1, 8]:
            self.add(
                Rook(
                    self,
                    image_file="assets/b_rook_png_128px.png",
                    file=file,
                    rank=8 if is_playing_white else 1,
                    is_playing_white=is_playing_white,
                )
            )