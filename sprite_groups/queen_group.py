from typing import TYPE_CHECKING

import pygame as pg

from sprites.queen import Queen

if TYPE_CHECKING:
    _QueenGroupBase = pg.sprite.Group[Queen]
else:
    _QueenGroupBase = pg.sprite.Group


class WhiteQueens(_QueenGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        self.add(
            Queen(
                self,
                image_file="assets/w_queen_png_128px.png",
                file=4,
                rank=1 if is_playing_white else 8,
                is_playing_white=is_playing_white,
            )
        )


class BlackQueens(_QueenGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        self.add(
            Queen(
                self,
                image_file="assets/b_queen_png_128px.png",
                file=4,
                rank=8 if is_playing_white else 1,
                is_playing_white=is_playing_white,
            )
        )
