from typing import TYPE_CHECKING

import pygame as pg

from sprites.bishop import Bishop

if TYPE_CHECKING:
    _BishopGroupBase = pg.sprite.Group[Bishop]
else:
    _BishopGroupBase = pg.sprite.Group


class WhiteBishops(_BishopGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        for file in [3, 6]:
            self.add(
                Bishop(
                    self,
                    image_file="assets/w_bishop_png_128px.png",
                    file=file,
                    rank=1 if is_playing_white else 8,
                    is_playing_white=is_playing_white,
                )
            )


class BlackBishops(_BishopGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        for file in [3, 6]:
            self.add(
                Bishop(
                    self,
                    image_file="assets/b_bishop_png_128px.png",
                    file=file,
                    rank=8 if is_playing_white else 1,
                    is_playing_white=is_playing_white,
                )
            )
