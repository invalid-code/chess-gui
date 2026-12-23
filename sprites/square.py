from typing import Any

import pygame as pg


class Square(pg.sprite.Sprite):
    def __init__(
        self,
        *groups: pg.sprite.AbstractGroup[Any],
        fill: tuple[int, int, int] = (0, 0, 0),
        rank: int = 1,
        file: int = 1,
        is_playing_white: bool = False,
    ) -> None:
        super().__init__(*groups)
        self.image = pg.Surface((50, 50))
        self.image.fill(fill)
        self.rect = self.image.get_rect()
        self.rect.left = (file - 1) * 50
        self.rect.top = (rank - 1) * 50
        self.file = file if is_playing_white else 9 - file
        self.rank = 9 - rank if is_playing_white else rank
