from abc import abstractmethod
from typing import Any

import pygame as pg


class Piece(pg.sprite.Sprite):
    def __init__(
        self,
        *groups: pg.sprite.AbstractGroup[Any],
        image_file: str = "",
        file: int = 1,
        rank: int = 1,
        is_playing_white: bool = False,
    ) -> None:
        super().__init__(*groups)
        self.file = file if is_playing_white else 9 - file
        self.rank = rank if is_playing_white else 9 - rank
        self.image = pg.image.load(image_file).convert_alpha()
        self.image = pg.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.left = (file - 1) * 50
        self.rect.top = (8 - rank) * 50
        self.is_pinned: bool = False

    def move(self, move_file: int, move_rank: int, is_playing_white: bool) -> None:
        self.file = move_file
        self.rank = move_rank
        self.rect.left = (self.file - 1 if is_playing_white else 8 - self.file) * 50
        self.rect.top = (8 - self.rank if is_playing_white else self.rank - 1) * 50

    @abstractmethod
    def allowed_move(self, move_file: int, move_rank: int) -> bool:
        pass

    @abstractmethod
    def allowed_take(self, move_file: int, move_rank: int) -> bool:
        pass
