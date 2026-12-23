from typing import TYPE_CHECKING

import pygame as pg

from sprites.square import Square

if TYPE_CHECKING:
    _SquareGroupBase = pg.sprite.Group[Square]
else:
    _SquareGroupBase = pg.sprite.Group


class Squares(_SquareGroupBase):
    def __init__(self, is_playing_white: bool) -> None:
        super().__init__()
        for rank in range(1, 9):
            for file in range(1, 9):
                if rank % 2 == 0:
                    if file % 2 == 0:
                        self.add(
                            Square(
                                self,
                                fill=(255, 255, 255) if is_playing_white else (0, 0, 0),
                                file=file,
                                rank=rank,
                                is_playing_white=is_playing_white,
                            )
                        )
                    else:
                        self.add(
                            Square(
                                self,
                                fill=(0, 0, 0) if is_playing_white else (255, 255, 255),
                                file=file,
                                rank=rank,
                                is_playing_white=is_playing_white,
                            )
                        )
                else:
                    if file % 2 == 0:
                        self.add(
                            Square(
                                self,
                                fill=(0, 0, 0) if is_playing_white else (255, 255, 255),
                                file=file,
                                rank=rank,
                                is_playing_white=is_playing_white,
                            )
                        )
                    else:
                        self.add(
                            Square(
                                self,
                                fill=(255, 255, 255) if is_playing_white else (0, 0, 0),
                                file=file,
                                rank=rank,
                                is_playing_white=is_playing_white,
                            )
                        )
