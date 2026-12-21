import random
from abc import abstractmethod
from typing import TYPE_CHECKING, Any

import pygame as pg
from pygame.event import Event

WIDTH, HEIGHT = (900, 600)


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


class Knight(Piece):
    def __init__(
        self,
        *groups: pg.sprite.AbstractGroup[Any],
        image_file: str = "",
        file: int = 1,
        rank: int = 1,
        is_playing_white: bool = False,
    ) -> None:
        super().__init__(
            *groups,
            image_file=image_file,
            file=file,
            rank=rank,
            is_playing_white=is_playing_white,
        )

    def allowed_move(self, move_file: int, move_rank: int) -> bool:
        return (
            (
                move_rank == self.rank + 2
                and (move_file == self.file + 1 or move_file == self.file - 1)
            )
            or (
                move_rank == self.rank - 2
                and (move_file == self.file + 1 or move_file == self.file - 1)
            )
            or (
                move_file == self.file + 2
                and (move_rank == self.rank + 1 or move_rank == self.rank - 1)
            )
            or (
                move_file == self.file - 2
                and (move_rank == self.rank + 1 or move_rank == self.rank - 1)
            )
        )

    def allowed_take(self, move_file: int, move_rank: int) -> bool:
        return self.allowed_move(move_file, move_rank)


class Bishop(Piece):
    def __init__(
        self,
        *groups: pg.sprite.AbstractGroup[Any],
        image_file: str = "",
        file: int = 1,
        rank: int = 1,
        is_playing_white: bool = False,
    ) -> None:
        super().__init__(
            *groups,
            image_file=image_file,
            file=file,
            rank=rank,
            is_playing_white=is_playing_white,
        )

    def allowed_move(self, move_file: int, move_rank: int) -> bool:
        return abs(move_file - self.file) == abs(move_rank - self.rank)

    def allowed_take(self, move_file: int, move_rank: int) -> bool:
        return self.allowed_move(move_file, move_rank)


class Rook(Piece):
    def __init__(
        self,
        *groups: pg.sprite.AbstractGroup[Any],
        image_file: str = "",
        file: int = 1,
        rank: int = 1,
        is_playing_white: bool = False,
    ) -> None:
        super().__init__(
            *groups,
            image_file=image_file,
            file=file,
            rank=rank,
            is_playing_white=is_playing_white,
        )
        self.first_move = True

    def move(self, move_file: int, move_rank: int, is_playing_white: bool) -> None:
        if self.first_move:
            self.first_move = False
        super().move(move_file, move_rank, is_playing_white)

    def allowed_move(self, move_file: int, move_rank: int) -> bool:
        return move_file == self.file or move_rank == self.rank

    def allowed_take(self, move_file: int, move_rank: int) -> bool:
        return self.allowed_move(move_file, move_rank)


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


class King(Piece):
    def __init__(
        self,
        *groups: pg.sprite.AbstractGroup[Any],
        image_file: str = "",
        file: int = 1,
        rank: int = 1,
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
        self.first_move = True

    def move(self, move_file: int, move_rank: int, is_playing_white: bool) -> None:
        if self.first_move:
            self.first_move = False
        super().move(move_file, move_rank, is_playing_white)

    def allowed_move(self, move_file: int, move_rank: int) -> bool:
        return (
            abs(move_file - self.file) <= 1
            and abs(move_rank - self.rank) <= 1
            or self.first_move
            and abs(move_file - self.file) == 2
        )

    def allowed_take(self, move_file: int, move_rank: int) -> bool:
        return self.allowed_move(move_file, move_rank)


if TYPE_CHECKING:
    _SquareGroupBase = pg.sprite.Group[Square]
    _PawnGroupBase = pg.sprite.Group[Pawn]
    _KnightGroupBase = pg.sprite.Group[Knight]
    _BishopGroupBase = pg.sprite.Group[Bishop]
    _RookGroupBase = pg.sprite.Group[Rook]
    _QueenGroupBase = pg.sprite.Group[Queen]
else:
    _SquareGroupBase = pg.sprite.Group
    _PawnGroupBase = pg.sprite.Group
    _KnightGroupBase = pg.sprite.Group
    _BishopGroupBase = pg.sprite.Group
    _RookGroupBase = pg.sprite.Group
    _QueenGroupBase = pg.sprite.Group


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


TakeablePiece = Pawn | Knight | Bishop | Rook | Queen
TakeablePieceGroup = (
    BlackPawns
    | BlackKnights
    | BlackBishops
    | BlackRooks
    | BlackQueens
    | WhitePawns
    | WhiteKnights
    | WhiteBishops
    | WhiteRooks
    | WhiteQueens
)


def check_horizontal(
    is_moving_blocked: bool,
    selected_piece: Rook | Queen,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    is_playing_white: bool,
    move_file: int,
    move_rank: int,
):
    if is_playing_white:
        if selected_piece.file < move_file:
            # going right
            for white_pawn in white_pawns:
                if white_pawn.rank == move_rank and (
                    white_pawn.file < move_file
                    and selected_piece.file < white_pawn.file
                ):
                    is_moving_blocked = True
                    break
            for white_knight in white_knights:
                if white_knight.rank == move_rank and (
                    white_knight.file < move_file
                    and selected_piece.file < white_knight.file
                ):
                    is_moving_blocked = True
                    break
            for white_bishop in white_bishops:
                if white_bishop.rank == move_rank and (
                    white_bishop.file < move_file
                    and selected_piece.file < white_bishop.file
                ):
                    is_moving_blocked = True
                    break
            for white_rook in white_rooks:
                if selected_piece == white_rook:
                    continue
                if white_rook.rank == move_rank and (
                    white_rook.file < move_file
                    and selected_piece.file < white_rook.file
                ):
                    is_moving_blocked = True
                    break
            for white_queen in white_queens:
                if selected_piece == white_queen:
                    continue
                if white_queen.rank == move_rank and (
                    white_queen.file < move_file
                    and selected_piece.file < white_queen.file
                ):
                    is_moving_blocked = True
                    break
            if white_king.rank == move_rank and (
                white_king.file < move_file and selected_piece.file < white_king.file
            ):
                is_moving_blocked = True
        else:
            # going left
            for white_pawn in white_pawns:
                if white_pawn.rank == move_rank and (
                    white_pawn.file > move_file
                    and selected_piece.file > white_pawn.file
                ):
                    is_moving_blocked = True
                    break
            for white_knight in white_knights:
                if white_knight.rank == move_rank and (
                    white_knight.file > move_file
                    and selected_piece.file > white_knight.file
                ):
                    is_moving_blocked = True
                    break
            for white_bishop in white_bishops:
                if white_bishop.rank == move_rank and (
                    white_bishop.file > move_file
                    and selected_piece.file > white_bishop.file
                ):
                    is_moving_blocked = True
                    break
            for white_rook in white_rooks:
                if selected_piece == white_rook:
                    continue
                if white_rook.rank == move_rank and (
                    white_rook.file > move_file
                    and selected_piece.file > white_rook.file
                ):
                    is_moving_blocked = True
                    break
            for white_queen in white_queens:
                if selected_piece == white_queen:
                    continue
                if white_queen.rank == move_rank and (
                    white_queen.file > move_file
                    and selected_piece.file > white_queen.file
                ):
                    is_moving_blocked = True
                    break
            if white_king.rank == move_rank and (
                white_king.file > move_file and selected_piece.file > white_king.file
            ):
                is_moving_blocked = True
    else:
        if selected_piece.file < move_file:
            # going right
            for black_pawn in black_pawns:
                if black_pawn.rank == move_rank and (
                    black_pawn.file < move_file
                    and selected_piece.file < black_pawn.file
                ):
                    is_moving_blocked = True
                    break
            for black_knight in black_knights:
                if black_knight.rank == move_rank and (
                    black_knight.file < move_file
                    and selected_piece.file < black_knight.file
                ):
                    is_moving_blocked = True
                    break
            for black_bishop in black_bishops:
                if black_bishop.rank == move_rank and (
                    black_bishop.file < move_file
                    and selected_piece.file < black_bishop.file
                ):
                    is_moving_blocked = True
                    break
            for black_rook in black_rooks:
                if selected_piece == black_rook:
                    continue
                if black_rook.rank == move_rank and (
                    black_rook.file < move_file
                    and selected_piece.file < black_rook.file
                ):
                    is_moving_blocked = True
                    break
            for black_queen in black_queens:
                if selected_piece == black_queen:
                    continue
                if black_queen.rank == move_rank and (
                    black_queen.file < move_file
                    and selected_piece.file < black_queen.file
                ):
                    is_moving_blocked = True
                    break
            if black_king.rank == move_rank and (
                black_king.file < move_file and selected_piece.file < black_king.file
            ):
                is_moving_blocked = True
        else:
            # going left
            for black_pawn in black_pawns:
                if black_pawn.rank == move_rank and (
                    black_pawn.file > move_file
                    and selected_piece.file > black_pawn.file
                ):
                    is_moving_blocked = True
                    break
            for black_knight in black_knights:
                if black_knight.rank == move_rank and (
                    black_knight.file > move_file
                    and selected_piece.file > black_knight.file
                ):
                    is_moving_blocked = True
                    break
            for black_bishop in black_bishops:
                if black_bishop.rank == move_rank and (
                    black_bishop.file > move_file
                    and selected_piece.file > black_bishop.file
                ):
                    is_moving_blocked = True
                    break
            for black_rook in black_rooks:
                if selected_piece == black_rook:
                    continue
                if black_rook.rank == move_rank and (
                    black_rook.file > move_file
                    and selected_piece.file > black_rook.file
                ):
                    is_moving_blocked = True
                    break
            for black_queen in black_queens:
                if selected_piece == black_queen:
                    continue
                if black_queen.rank == move_rank and (
                    black_queen.file > move_file
                    and selected_piece.file > black_queen.file
                ):
                    is_moving_blocked = True
                    break
            if black_king.rank == move_rank and (
                black_king.file > move_file and selected_piece.file > black_king.file
            ):
                is_moving_blocked = True
    return is_moving_blocked


def check_vertical(
    is_moving_blocked: bool,
    selected_piece: Rook | Queen,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    is_playing_white: bool,
    move_file: int,
    move_rank: int,
):
    if is_playing_white:
        if selected_piece.rank < move_rank:
            # going up
            for white_pawn in white_pawns:
                if white_pawn.file == move_file and (
                    white_pawn.rank < move_rank
                    and selected_piece.rank < white_pawn.rank
                ):
                    is_moving_blocked = True
                    break
            for white_knight in white_knights:
                if white_knight.file == move_file and (
                    white_knight.rank < move_rank
                    and selected_piece.rank < white_knight.rank
                ):
                    is_moving_blocked = True
                    break
            for white_bishop in white_bishops:
                if white_bishop.file == move_file and (
                    white_bishop.rank < move_rank
                    and selected_piece.rank < white_bishop.rank
                ):
                    is_moving_blocked = True
                    break
            for white_rook in white_rooks:
                if selected_piece == white_rook:
                    continue
                if white_rook.file == move_file and (
                    white_rook.rank < move_rank
                    and selected_piece.rank < white_rook.rank
                ):
                    is_moving_blocked = True
                    break
            for white_queen in white_queens:
                if selected_piece == white_queen:
                    continue
                if white_queen.file == move_file and (
                    white_queen.rank < move_rank
                    and selected_piece.rank < white_queen.rank
                ):
                    is_moving_blocked = True
                    break
            if white_king.file == move_file and (
                white_king.rank < move_rank and selected_piece.rank < white_king.rank
            ):
                is_moving_blocked = True
        else:
            # going down
            for white_pawn in white_pawns:
                if white_pawn.file == move_file and (
                    white_pawn.rank > move_rank
                    and selected_piece.rank > white_pawn.rank
                ):
                    is_moving_blocked = True
                    break
            for white_knight in white_knights:
                if white_knight.file == move_file and (
                    white_knight.rank > move_rank
                    and selected_piece.rank > white_knight.rank
                ):
                    is_moving_blocked = True
                    break
            for white_bishop in white_bishops:
                if white_bishop.file == move_file and (
                    white_bishop.rank > move_rank
                    and selected_piece.rank > white_bishop.rank
                ):
                    is_moving_blocked = True
                    break
            for white_rook in white_rooks:
                if selected_piece == white_rook:
                    continue
                if white_rook.file == move_file and (
                    white_rook.rank > move_rank
                    and selected_piece.rank > white_rook.rank
                ):
                    is_moving_blocked = True
                    break
            for white_queen in white_queens:
                if selected_piece == white_queen:
                    continue
                if white_queen.file == move_file and (
                    white_queen.rank > move_rank
                    and selected_piece.rank > white_queen.rank
                ):
                    is_moving_blocked = True
                    break
            if white_king.file == move_file and (
                white_king.rank > move_rank and selected_piece.rank > white_king.rank
            ):
                is_moving_blocked = True
    else:
        if selected_piece.rank < move_rank:
            # going up
            for black_pawn in black_pawns:
                if black_pawn.file == move_file and (
                    black_pawn.rank < move_rank
                    and selected_piece.rank < black_pawn.rank
                ):
                    is_moving_blocked = True
                    break
            for black_knight in black_knights:
                if black_knight.file == move_file and (
                    black_knight.rank < move_rank
                    and selected_piece.rank < black_knight.rank
                ):
                    is_moving_blocked = True
                    break
            for black_bishop in black_bishops:
                if black_bishop.file == move_file and (
                    black_bishop.rank < move_rank
                    and selected_piece.rank < black_bishop.rank
                ):
                    is_moving_blocked = True
                    break
            for black_rook in black_rooks:
                if selected_piece == black_rook:
                    continue
                if black_rook.file == move_file and (
                    black_rook.rank < move_rank
                    and selected_piece.rank < black_rook.rank
                ):
                    is_moving_blocked = True
                    break
            for black_queen in black_queens:
                if selected_piece == black_queen:
                    continue
                if black_queen.file == move_file and (
                    black_queen.rank < move_rank
                    and selected_piece.rank < black_queen.rank
                ):
                    is_moving_blocked = True
                    break
            if black_king.file == move_file and (
                black_king.rank < move_rank and selected_piece.rank < black_king.rank
            ):
                is_moving_blocked = True
        else:
            # going down
            for black_pawn in black_pawns:
                if black_pawn.file == move_file and (
                    black_pawn.rank > move_rank
                    and selected_piece.rank > black_pawn.rank
                ):
                    is_moving_blocked = True
                    break
            for black_knight in black_knights:
                if black_knight.file == move_file and (
                    black_knight.rank > move_rank
                    and selected_piece.rank > black_knight.rank
                ):
                    is_moving_blocked = True
                    break
            for black_bishop in black_bishops:
                if black_bishop.file == move_file and (
                    black_bishop.rank > move_rank
                    and selected_piece.rank > black_bishop.rank
                ):
                    is_moving_blocked = True
                    break
            for black_rook in black_rooks:
                if selected_piece == black_rook:
                    continue
                if black_rook.file == move_file and (
                    black_rook.rank > move_rank
                    and selected_piece.rank > black_rook.rank
                ):
                    is_moving_blocked = True
                    break
            for black_queen in black_queens:
                if selected_piece == black_queen:
                    continue
                if black_queen.file == move_file and (
                    black_queen.rank > move_rank
                    and selected_piece.rank > black_queen.rank
                ):
                    is_moving_blocked = True
                    break
            if black_king.file == move_file and (
                black_king.rank > move_rank and selected_piece.rank > black_king.rank
            ):
                is_moving_blocked = True
    return is_moving_blocked


def check_diag(
    is_moving_blocked: bool,
    selected_piece: Bishop | Queen,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    is_playing_white: bool,
    move_file: int,
    move_rank: int,
):
    if is_playing_white:
        for white_pawn in white_pawns:
            if abs(selected_piece.rank - white_pawn.rank) == abs(
                selected_piece.file - white_pawn.file
            ) and (
                (
                    abs(white_pawn.rank - move_rank) > 0
                    and abs(white_pawn.file - move_file) > 0
                )
                and abs(white_pawn.rank - move_rank) == abs(white_pawn.file - move_file)
            ):
                is_moving_blocked = True
                break
        for white_knight in white_knights:
            if abs(selected_piece.rank - white_knight.rank) == abs(
                selected_piece.file - white_knight.file
            ) and (
                (
                    abs(white_knight.rank - move_rank) > 0
                    and abs(white_knight.file - move_file) > 0
                )
                and abs(white_knight.rank - move_rank)
                == abs(white_knight.file - move_file)
            ):
                is_moving_blocked = True
                break
        for white_bishop in white_bishops:
            if selected_piece == white_bishop:
                continue
            if abs(selected_piece.rank - white_bishop.rank) == abs(
                selected_piece.file - white_bishop.file
            ) and (
                (
                    abs(white_bishop.rank - move_rank) > 0
                    and abs(white_bishop.file - move_file) > 0
                )
                and abs(white_bishop.rank - move_rank)
                == abs(white_bishop.file - move_file)
            ):
                is_moving_blocked = True
                break
        for white_rook in white_rooks:
            if abs(selected_piece.rank - white_rook.rank) == abs(
                selected_piece.file - white_rook.file
            ) and (
                (
                    abs(white_rook.rank - move_rank) > 0
                    and abs(white_rook.file - move_file) > 0
                )
                and abs(white_rook.rank - move_rank) == abs(white_rook.file - move_file)
            ):
                is_moving_blocked = True
                break
        for white_queen in white_queens:
            if selected_piece == white_queen:
                continue
            if abs(selected_piece.rank - white_queen.rank) == abs(
                selected_piece.file - white_queen.file
            ) and (
                (
                    abs(white_queen.rank - move_rank) > 0
                    and abs(white_queen.file - move_file) > 0
                )
                and abs(white_queen.rank - move_rank)
                == abs(white_queen.file - move_file)
            ):
                is_moving_blocked = True
                break
        if abs(selected_piece.rank - white_king.rank) == abs(
            selected_piece.file - white_king.file
        ) and (
            (
                abs(white_king.rank - move_rank) > 0
                and abs(white_king.file - move_file) > 0
            )
            and abs(white_king.rank - move_rank) == abs(white_king.file - move_file)
        ):
            is_moving_blocked = True
    else:
        for black_pawn in black_pawns:
            if abs(selected_piece.rank - black_pawn.rank) == abs(
                selected_piece.file - black_pawn.file
            ) and (
                (
                    abs(black_pawn.rank - move_rank) > 0
                    and abs(black_pawn.file - move_file) > 0
                )
                and abs(black_pawn.rank - move_rank) == abs(black_pawn.file - move_file)
            ):
                is_moving_blocked = True
                break
        for black_knight in black_knights:
            if abs(selected_piece.rank - black_knight.rank) == abs(
                selected_piece.file - black_knight.file
            ) and (
                (
                    abs(black_knight.rank - move_rank) > 0
                    and abs(black_knight.file - move_file) > 0
                )
                and abs(black_knight.rank - move_rank)
                == abs(black_knight.file - move_file)
            ):
                is_moving_blocked = True
                break
        for black_bishop in black_bishops:
            if selected_piece == black_bishop:
                continue
            if abs(selected_piece.rank - black_bishop.rank) == abs(
                selected_piece.file - black_bishop.file
            ) and (
                (
                    abs(black_bishop.rank - move_rank) > 0
                    and abs(black_bishop.file - move_file) > 0
                )
                and abs(black_bishop.rank - move_rank)
                == abs(black_bishop.file - move_file)
            ):
                is_moving_blocked = True
                break
        for black_rook in black_rooks:
            if abs(selected_piece.rank - black_rook.rank) == abs(
                selected_piece.file - black_rook.file
            ) and (
                (
                    abs(black_rook.rank - move_rank) > 0
                    and abs(black_rook.file - move_file) > 0
                )
                and abs(black_rook.rank - move_rank) == abs(black_rook.file - move_file)
            ):
                is_moving_blocked = True
                break
        for black_queen in black_queens:
            if selected_piece == black_queen:
                continue
            if abs(selected_piece.rank - black_queen.rank) == abs(
                selected_piece.file - black_queen.file
            ) and (
                (
                    abs(black_queen.rank - move_rank) > 0
                    and abs(black_queen.file - move_file) > 0
                )
                and abs(black_queen.rank - move_rank)
                == abs(black_queen.file - move_file)
            ):
                is_moving_blocked = True
                break
        if abs(selected_piece.rank - black_king.rank) == abs(
            selected_piece.file - black_king.file
        ) and (
            (
                abs(black_king.rank - move_rank) > 0
                and abs(black_king.file - move_file) > 0
            )
            and abs(black_king.rank - move_rank) == abs(black_king.file - move_file)
        ):
            is_moving_blocked = True
    return is_moving_blocked


def select_piece(
    selected_piece: Piece | None,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    is_player_turn: bool,
    is_playing_white: bool,
    event: Event,
) -> Piece | None:
    if is_player_turn:
        if is_playing_white:
            for white_pawn in white_pawns:
                if white_pawn.rect.collidepoint(event.pos):
                    selected_piece = white_pawn
                    break
            for white_knight in white_knights:
                if white_knight.rect.collidepoint(event.pos):
                    selected_piece = white_knight
                    break
            for white_bishop in white_bishops:
                if white_bishop.rect.collidepoint(event.pos):
                    selected_piece = white_bishop
                    break
            for white_rook in white_rooks:
                if white_rook.rect.collidepoint(event.pos):
                    selected_piece = white_rook
                    break
            for white_queen in white_queens:
                if white_queen.rect.collidepoint(event.pos):
                    selected_piece = white_queen
                    break
            if white_king.rect.collidepoint(event.pos):
                selected_piece = white_king
        else:
            for black_pawn in black_pawns:
                if black_pawn.rect.collidepoint(event.pos):
                    selected_piece = black_pawn
                    break
            for black_knight in black_knights:
                if black_knight.rect.collidepoint(event.pos):
                    selected_piece = black_knight
                    break
            for black_bishop in black_bishops:
                if black_bishop.rect.collidepoint(event.pos):
                    selected_piece = black_bishop
                    break
            for black_rook in black_rooks:
                if black_rook.rect.collidepoint(event.pos):
                    selected_piece = black_rook
                    break
            for black_queen in black_queens:
                if black_queen.rect.collidepoint(event.pos):
                    selected_piece = black_queen
                    break
            if black_king.rect.collidepoint(event.pos):
                selected_piece = black_king
    else:
        if is_playing_white:
            for black_pawn in black_pawns:
                if black_pawn.rect.collidepoint(event.pos):
                    selected_piece = black_pawn
                    break
            for black_knight in black_knights:
                if black_knight.rect.collidepoint(event.pos):
                    selected_piece = black_knight
                    break
            for black_bishop in black_bishops:
                if black_bishop.rect.collidepoint(event.pos):
                    selected_piece = black_bishop
                    break
            for black_rook in black_rooks:
                if black_rook.rect.collidepoint(event.pos):
                    selected_piece = black_rook
                    break
            for black_queen in black_queens:
                if black_queen.rect.collidepoint(event.pos):
                    selected_piece = black_queen
                    break
            if black_king.rect.collidepoint(event.pos):
                selected_piece = black_king
        else:
            for white_pawn in white_pawns:
                if white_pawn.rect.collidepoint(event.pos):
                    selected_piece = white_pawn
                    break
            for white_knight in white_knights:
                if white_knight.rect.collidepoint(event.pos):
                    selected_piece = white_knight
                    break
            for white_bishop in white_bishops:
                if white_bishop.rect.collidepoint(event.pos):
                    selected_piece = white_bishop
                    break
            for white_rook in white_rooks:
                if white_rook.rect.collidepoint(event.pos):
                    selected_piece = white_rook
                    break
            for white_queen in white_queens:
                if white_queen.rect.collidepoint(event.pos):
                    selected_piece = white_queen
                    break
            if white_king.rect.collidepoint(event.pos):
                selected_piece = white_king

    return selected_piece


def check_is_check(
    is_check: bool,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    black_king: King,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    white_king: King,
    is_playing_white: bool,
) -> tuple[bool, TakeablePiece | None]:
    checking_piece: TakeablePiece | None = None
    if is_playing_white:
        for white_pawn in white_pawns:
            if white_pawn.allowed_take(black_king.file, black_king.rank):
                is_check = True
                checking_piece = white_pawn
                break
        for white_knight in white_knights:
            if white_knight.allowed_take(black_king.file, black_king.rank):
                is_check = True
                checking_piece = white_knight
                break
        for white_bishop in white_bishops:
            if white_bishop.allowed_take(black_king.file, black_king.rank):
                is_check = True
                checking_piece = white_bishop
                break
        for white_rook in white_rooks:
            if white_rook.allowed_take(black_king.file, black_king.rank):
                is_check = True
                checking_piece = white_rook
                break
        for white_queen in white_queens:
            if white_queen.allowed_take(black_king.file, black_king.rank):
                is_check = True
                checking_piece = white_queen
                break
    else:
        for black_pawn in black_pawns:
            if black_pawn.allowed_take(white_king.file, white_king.rank):
                is_check = True
                checking_piece = black_pawn
                break
        for black_knight in black_knights:
            if black_knight.allowed_take(white_king.file, white_king.rank):
                is_check = True
                checking_piece = black_knight
                break
        for black_bishop in black_bishops:
            if black_bishop.allowed_take(white_king.file, white_king.rank):
                is_check = True
                checking_piece = black_bishop
                break
        for black_rook in black_rooks:
            if black_rook.allowed_take(white_king.file, white_king.rank):
                is_check = True
                checking_piece = black_rook
                break
        for black_queen in black_queens:
            if black_queen.allowed_take(white_king.file, white_king.rank):
                is_check = True
                checking_piece = black_queen
                break
    return is_check, checking_piece


def check_moving_occupied(
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    is_playing_white: bool,
    event: Event,
):
    is_moving_occupied = False
    if is_playing_white:
        for white_pawn in white_pawns:
            if white_pawn.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        for white_knight in white_knights:
            if white_knight.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        for white_bishop in white_bishops:
            if white_bishop.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        for white_rook in white_rooks:
            if white_rook.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        for white_queen in white_queens:
            if white_queen.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        if white_king.rect.collidepoint(event.pos):
            is_moving_occupied = True
    else:
        for black_pawn in black_pawns:
            if black_pawn.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        for black_knight in black_knights:
            if black_knight.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        for black_bishop in black_bishops:
            if black_bishop.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        for black_rook in black_rooks:
            if black_rook.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        for black_queen in black_queens:
            if black_queen.rect.collidepoint(event.pos):
                is_moving_occupied = True
                break
        if black_king.rect.collidepoint(event.pos):
            is_moving_occupied = True
    return is_moving_occupied


def check_is_taking(
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    is_playing_white: bool,
    move_file: int,
    move_rank: int,
) -> tuple[bool, TakeablePiece | None, TakeablePieceGroup | None]:
    is_taking = False
    taken_piece: TakeablePiece | None = None
    taken_piece_group: TakeablePieceGroup | None = None
    if is_playing_white:
        for black_pawn in black_pawns:
            if black_pawn.file == move_file:
                if black_pawn.rank == move_rank:
                    black_pawn.is_en_passant = False
                    taken_piece = black_pawn
                    taken_piece_group = black_pawns
                    is_taking = True
                elif black_pawn.is_en_passant and black_pawn.rank + 1 == move_rank:
                    taken_piece = black_pawn
                    taken_piece_group = black_pawns
                    is_taking = True
        for black_knight in black_knights:
            if black_knight.file == move_file and black_knight.rank == move_rank:
                taken_piece = black_knight
                taken_piece_group = black_knights
                is_taking = True
        for black_bishop in black_bishops:
            if black_bishop.file == move_file and black_bishop.rank == move_rank:
                taken_piece = black_bishop
                taken_piece_group = black_bishops
                is_taking = True
        for black_rook in black_rooks:
            if black_rook.file == move_file and black_rook.rank == move_rank:
                taken_piece = black_rook
                taken_piece_group = black_rooks
                is_taking = True
        for black_queen in black_queens:
            if black_queen.file == move_file and black_queen.rank == move_rank:
                taken_piece = black_queen
                taken_piece_group = black_queens
                is_taking = True
    else:
        for white_pawn in white_pawns:
            if white_pawn.file == move_file:
                if white_pawn.rank == move_rank:
                    white_pawn.is_en_passant = False
                    taken_piece = white_pawn
                    taken_piece_group = white_pawns
                    is_taking = True
                elif white_pawn.is_en_passant and white_pawn.rank + 1 == move_rank:
                    taken_piece = white_pawn
                    taken_piece_group = white_pawns
                    is_taking = True

        for white_knight in white_knights:
            if white_knight.file == move_file and white_knight.rank == move_rank:
                taken_piece = white_knight
                taken_piece_group = white_knights
                is_taking = True
        for white_bishop in white_bishops:
            if white_bishop.file == move_file and white_bishop.rank == move_rank:
                taken_piece = white_bishop
                taken_piece_group = white_bishops
                is_taking = True
        for white_rook in white_rooks:
            if white_rook.file == move_file and white_rook.rank == move_rank:
                taken_piece = white_rook
                taken_piece_group = white_rooks
                is_taking = True
        for white_queen in white_queens:
            if white_queen.file == move_file and white_queen.rank == move_rank:
                taken_piece = white_queen
                taken_piece_group = white_queens
                is_taking = True

    return is_taking, taken_piece, taken_piece_group


def check_take_checking_piece(
    is_checkmate: bool,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    is_playing_white: bool,
    in_check_allowed_moves: list[tuple[Piece, tuple[int, int]]],
    checking_piece: TakeablePiece,
):
    if is_playing_white:
        for black_pawn in black_pawns:
            if black_pawn.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (black_pawn, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        for black_knight in black_knights:
            if black_knight.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (black_knight, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        for black_bishop in black_bishops:
            if black_bishop.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (black_bishop, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        for black_rook in black_rooks:
            if black_rook.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (black_rook, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        for black_queen in black_queens:
            if black_queen.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (black_queen, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        if black_king.allowed_take(checking_piece.file, checking_piece.rank):
            is_checkmate = False
            for white_pawn in white_pawns:
                if white_pawn.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            for white_knight in white_knights:
                if white_knight.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            for white_bishop in white_bishops:
                if white_bishop.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            for white_rook in white_rooks:
                if white_rook.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            for white_queen in white_queens:
                if white_queen.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            if white_king.allowed_take(checking_piece.file, checking_piece.rank):
                is_checkmate = True
            if not is_checkmate:
                in_check_allowed_moves.append(
                    (black_king, (checking_piece.file, checking_piece.rank))
                )

    else:
        for white_pawn in white_pawns:
            if white_pawn.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (white_pawn, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        for white_knight in white_knights:
            if white_knight.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (white_knight, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        for white_bishop in white_bishops:
            if white_bishop.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (white_bishop, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        for white_rook in white_rooks:
            if white_rook.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (white_rook, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        for white_queen in white_queens:
            if white_queen.allowed_take(checking_piece.file, checking_piece.rank):
                in_check_allowed_moves.append(
                    (white_queen, (checking_piece.file, checking_piece.rank))
                )
                is_checkmate = False
        if white_king.allowed_take(checking_piece.file, checking_piece.rank):
            is_checkmate = False
            for black_pawn in black_pawns:
                if black_pawn.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            for black_knight in black_knights:
                if black_knight.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            for black_bishop in black_bishops:
                if black_bishop.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            for black_rook in black_rooks:
                if black_rook.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            for black_queen in black_queens:
                if black_queen.allowed_take(checking_piece.file, checking_piece.rank):
                    is_checkmate = True
            if black_king.allowed_take(checking_piece.file, checking_piece.rank):
                is_checkmate = True
            if not is_checkmate:
                in_check_allowed_moves.append(
                    (white_king, (checking_piece.file, checking_piece.rank))
                )
    return is_checkmate, in_check_allowed_moves


def check_diagonal_piece_blocking(
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    is_playing_white: bool,
    in_check_allowed_moves: list[tuple[Piece, tuple[int, int]]],
    checking_piece: Piece,
):
    is_checkmate = True
    for possible_file_i, possible_file in enumerate(
        range(
            min(checking_piece.file, black_king.file),
            max(checking_piece.file, black_king.file),
        )
    ):
        if is_playing_white:
            for black_pawn in black_pawns:
                if black_pawn.allowed_move(
                    possible_file, black_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_king, (possible_file, black_king.rank + possible_file_i))
                    )
            for black_knight in black_knights:
                if black_knight.allowed_move(
                    possible_file, black_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (
                            black_knight,
                            (possible_file, black_king.rank + possible_file_i),
                        )
                    )
            for black_bishop in black_bishops:
                if black_bishop.allowed_move(
                    possible_file, black_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (
                            black_bishop,
                            (possible_file, black_king.rank + possible_file_i),
                        )
                    )
            for black_rook in black_rooks:
                if black_rook.allowed_move(
                    possible_file, black_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_rook, (possible_file, black_king.rank + possible_file_i))
                    )
            for black_queen in black_queens:
                if black_queen.allowed_move(
                    possible_file, black_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (
                            black_queen,
                            (possible_file, black_king.rank + possible_file_i),
                        )
                    )
        else:
            for white_pawn in white_pawns:
                if white_pawn.allowed_move(
                    possible_file, white_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_pawn, (possible_file, white_king.rank + possible_file_i))
                    )
            for white_knight in white_knights:
                if white_knight.allowed_move(
                    possible_file, white_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (
                            white_knight,
                            (possible_file, white_king.rank + possible_file_i),
                        )
                    )
            for white_bishop in white_bishops:
                if white_bishop.allowed_move(
                    possible_file, white_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (
                            white_bishop,
                            (possible_file, white_king.rank + possible_file_i),
                        )
                    )
            for white_rook in white_rooks:
                if white_rook.allowed_move(
                    possible_file, white_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_rook, (possible_file, white_king.rank + possible_file_i))
                    )
            for white_queen in white_queens:
                if white_queen.allowed_move(
                    possible_file, white_king.rank + possible_file_i
                ):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (
                            white_queen,
                            (possible_file, white_king.rank + possible_file_i),
                        )
                    )
    return is_checkmate, in_check_allowed_moves


def check_horizontal_piece_blocking(
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    is_playing_white: bool,
    in_check_allowed_moves: list[tuple[Piece, tuple[int, int]]],
    checking_piece: Piece,
):
    is_checkmate = True
    for possible_file in range(
        min(checking_piece.file, black_king.file),
        max(checking_piece.file, black_king.file),
    ):
        if is_playing_white:
            for black_pawn in black_pawns:
                if black_pawn.allowed_move(possible_file, black_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_pawn, (possible_file, black_king.rank))
                    )
            for black_knight in black_knights:
                if black_knight.allowed_move(possible_file, black_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_knight, (possible_file, black_king.rank))
                    )
            for black_bishop in black_bishops:
                if black_bishop.allowed_move(possible_file, black_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_bishop, (possible_file, black_king.rank))
                    )
            for black_rook in black_rooks:
                if black_rook.allowed_move(possible_file, black_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_rook, (possible_file, black_king.rank))
                    )
            for black_queen in black_queens:
                if black_queen.allowed_move(possible_file, black_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_queen, (possible_file, black_king.rank))
                    )
        else:
            for white_pawn in white_pawns:
                if white_pawn.allowed_move(possible_file, white_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_pawn, (possible_file, white_king.rank))
                    )
            for white_knight in white_knights:
                if white_knight.allowed_move(possible_file, white_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_knight, (possible_file, white_king.rank))
                    )
            for white_bishop in white_bishops:
                if white_bishop.allowed_move(possible_file, white_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_bishop, (possible_file, white_king.rank))
                    )
            for white_rook in white_rooks:
                if white_rook.allowed_move(possible_file, white_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_rook, (possible_file, white_king.rank))
                    )
            for white_queen in white_queens:
                if white_queen.allowed_move(possible_file, white_king.rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_queen, (possible_file, white_king.rank))
                    )
    return is_checkmate, in_check_allowed_moves


def check_vertical_piece_blocking(
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    is_playing_white: bool,
    in_check_allowed_moves: list[tuple[Piece, tuple[int, int]]],
    checking_piece: Piece,
):
    is_checkmate = True
    for possible_rank in range(
        min(checking_piece.rank, black_king.rank),
        max(checking_piece.rank, black_king.rank),
    ):
        if is_playing_white:
            for black_pawn in black_pawns:
                if black_pawn.allowed_move(black_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_pawn, (black_king.file, possible_rank))
                    )
            for black_knight in black_knights:
                if black_knight.allowed_move(black_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_knight, (black_king.file, possible_rank))
                    )
            for black_bishop in black_bishops:
                if black_bishop.allowed_move(black_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_bishop, (black_king.file, possible_rank))
                    )
            for black_rook in black_rooks:
                if black_rook.allowed_move(black_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_rook, (black_king.file, possible_rank))
                    )
            for black_queen in black_queens:
                if black_queen.allowed_move(black_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (black_queen, (black_king.file, possible_rank))
                    )
        else:
            for white_pawn in white_pawns:
                if white_pawn.allowed_move(white_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_pawn, (white_king.file, possible_rank))
                    )
            for white_knight in white_knights:
                if white_knight.allowed_move(white_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_knight, (white_king.file, possible_rank))
                    )
            for white_bishop in white_bishops:
                if white_bishop.allowed_move(white_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_bishop, (white_king.file, possible_rank))
                    )
            for white_rook in white_rooks:
                if white_rook.allowed_move(white_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_rook, (white_king.file, possible_rank))
                    )
            for white_queen in white_queens:
                if white_queen.allowed_move(white_king.file, possible_rank):
                    is_checkmate = False
                    in_check_allowed_moves.append(
                        (white_queen, (white_king.file, possible_rank))
                    )
    return is_checkmate, in_check_allowed_moves


def capturable_king_moves(
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    is_playing_white: bool,
    in_check_allowed_moves: list[tuple[Piece, tuple[int, int]]],
    king_moves: list[tuple[int, int]],
    king_moves_shadow: list[tuple[int, int]],
):
    for king_move_file, king_move_rank in king_moves:
        allowed_move = True
        if is_playing_white:
            for white_pawn in white_pawns:
                if white_pawn.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            for white_knight in white_knights:
                if white_knight.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            for white_bishop in white_bishops:
                if white_bishop.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            for white_rook in white_rooks:
                if white_rook.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            for white_queen in white_queens:
                if white_queen.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            if white_king.allowed_take(king_move_file, king_move_rank):
                king_moves_shadow.remove((king_move_file, king_move_rank))
                allowed_move = False
        else:
            for black_pawn in black_pawns:
                if black_pawn.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            for black_knight in black_knights:
                if black_knight.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            for black_bishop in black_bishops:
                if black_bishop.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            for black_rook in black_rooks:
                if black_rook.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            for black_queen in black_queens:
                if black_queen.allowed_take(king_move_file, king_move_rank):
                    king_moves_shadow.remove((king_move_file, king_move_rank))
                    allowed_move = False
            if black_king.allowed_take(king_move_file, king_move_rank):
                king_moves_shadow.remove((king_move_file, king_move_rank))
                allowed_move = False
        if allowed_move:
            in_check_allowed_moves.append(
                (white_king, (king_move_file, king_move_rank))
            )

    return king_moves_shadow, in_check_allowed_moves


def allowed_king_moves(
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    is_playing_white: bool,
):
    king_moves: list[tuple[int, int]] = []
    for move_file, move_rank in [(1, 1), (1, -1), (-1, 1), (-1, -1), (0, 1), (0, -1)]:
        has_piece = False
        if is_playing_white:
            cur_move_file = max(1, min(black_king.file + move_file, 8))
            cur_move_rank = max(1, min(black_king.rank + move_rank, 8))
            for black_pawn in black_pawns:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    black_pawn.file == cur_move_file
                    and black_pawn.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for black_knight in black_knights:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    black_knight.file == cur_move_file
                    and black_knight.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for black_bishop in black_bishops:
                if (
                    not (
                        cur_move_file,
                        cur_move_file,
                    )
                    in king_moves
                ) and (
                    black_bishop.file == cur_move_file
                    and black_bishop.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for black_rook in black_rooks:
                if (
                    not (
                        cur_move_file,
                        cur_move_file,
                    )
                    in king_moves
                ) and (
                    black_rook.file == cur_move_file
                    and black_rook.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for black_queen in black_queens:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    black_queen.file == cur_move_file
                    and black_queen.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for white_pawn in white_pawns:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    white_pawn.file == cur_move_file
                    and white_pawn.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for white_knight in white_knights:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    white_knight.file == cur_move_file
                    and white_knight.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for white_bishop in white_bishops:
                if (
                    not (
                        cur_move_file,
                        cur_move_file,
                    )
                    in king_moves
                ) and (
                    white_bishop.file == cur_move_file
                    and white_bishop.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for white_rook in white_rooks:
                if (
                    not (
                        cur_move_file,
                        cur_move_file,
                    )
                    in king_moves
                ) and (
                    white_rook.file == cur_move_file
                    and white_rook.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for white_queen in white_queens:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    white_queen.file == cur_move_file
                    and white_queen.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            if black_king.file == cur_move_file and black_king.rank == cur_move_rank:
                has_piece = True
        else:
            cur_move_file = max(1, min(white_king.file + move_file, 8))
            cur_move_rank = max(1, min(white_king.rank + move_rank, 8))
            for white_pawn in white_pawns:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    white_pawn.file == cur_move_file
                    and white_pawn.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for white_knight in white_knights:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    white_knight.file == cur_move_file
                    and white_knight.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for white_bishop in white_bishops:
                if (
                    not (
                        cur_move_file,
                        cur_move_file,
                    )
                    in king_moves
                ) and (
                    white_bishop.file == cur_move_file
                    and white_bishop.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for white_rook in white_rooks:
                if (
                    not (
                        cur_move_file,
                        cur_move_file,
                    )
                    in king_moves
                ) and (
                    white_rook.file == cur_move_file
                    and white_rook.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for white_queen in white_queens:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    white_queen.file == cur_move_file
                    and white_queen.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for black_pawn in black_pawns:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    black_pawn.file == cur_move_file
                    and black_pawn.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for black_knight in black_knights:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    black_knight.file == cur_move_file
                    and black_knight.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for black_bishop in black_bishops:
                if (
                    not (
                        cur_move_file,
                        cur_move_file,
                    )
                    in king_moves
                ) and (
                    black_bishop.file == cur_move_file
                    and black_bishop.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for black_rook in black_rooks:
                if (
                    not (
                        cur_move_file,
                        cur_move_file,
                    )
                    in king_moves
                ) and (
                    black_rook.file == cur_move_file
                    and black_rook.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            for black_queen in black_queens:
                if (
                    not (
                        cur_move_file,
                        cur_move_rank,
                    )
                    in king_moves
                ) and (
                    black_queen.file == cur_move_file
                    and black_queen.rank == cur_move_rank
                ):
                    has_piece = True
                    break
            if white_king.file == cur_move_file and white_king.rank == cur_move_rank:
                has_piece = True
        if not has_piece:
            king_moves.append((cur_move_file, cur_move_rank))
    return king_moves


def check_horizontal_pin(
    selected_piece: Piece,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    is_playing_white: bool,
):
    if is_playing_white:
        for black_pawn in black_pawns:
            if (
                black_pawn.rank == black_king.rank
                and abs(black_pawn.file - black_king.file) < selected_piece.file
            ):
                black_pawn.is_pinned = True
            else:
                black_pawn.is_pinned = False
        for black_knight in black_knights:
            if (
                black_knight.rank == black_king.rank
                and abs(black_knight.file - black_king.file) < selected_piece.file
            ):
                black_knight.is_pinned = True
            else:
                black_knight.is_pinned = False
        for black_bishop in black_bishops:
            if (
                black_bishop.rank == black_king.rank
                and abs(black_bishop.file - black_king.file) < selected_piece.file
            ):
                black_bishop.is_pinned = True
            else:
                black_bishop.is_pinned = False
        for black_rook in black_rooks:
            if (
                black_rook.rank == black_king.rank
                and abs(black_rook.file - black_king.file) < selected_piece.file
            ):
                black_rook.is_pinned = True
            else:
                black_rook.is_pinned = False
        for black_queen in black_queens:
            if (
                black_queen.rank == black_king.rank
                and abs(black_queen.file - black_king.file) < selected_piece.file
            ):
                black_queen.is_pinned = True
            else:
                black_queen.is_pinned = False
    else:
        for white_pawn in white_pawns:
            if (
                white_pawn.rank == white_king.rank
                and abs(white_pawn.file - white_king.file) < selected_piece.file
            ):
                white_pawn.is_pinned = True
            else:
                white_pawn.is_pinned = False
        for white_knight in white_knights:
            if (
                white_knight.rank == white_king.rank
                and abs(white_knight.file - white_king.file) < selected_piece.file
            ):
                white_knight.is_pinned = True
            else:
                white_knight.is_pinned = False
        for white_bishop in white_bishops:
            if (
                white_bishop.rank == white_king.rank
                and abs(white_bishop.file - white_king.file) < selected_piece.file
            ):
                white_bishop.is_pinned = True
            else:
                white_bishop.is_pinned = False
        for white_rook in white_rooks:
            if (
                white_rook.rank == white_king.rank
                and abs(white_rook.file - white_king.file) < selected_piece.file
            ):
                white_rook.is_pinned = True
            else:
                white_rook.is_pinned = False
        for white_queen in white_queens:
            if (
                white_queen.rank == white_king.rank
                and abs(white_queen.file - white_king.file) < selected_piece.file
            ):
                white_queen.is_pinned = True
            else:
                white_queen.is_pinned = False


def check_vertical_pin(
    selected_piece: Piece,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    is_playing_white: bool,
):
    if is_playing_white:
        for black_knight in black_knights:
            if (
                black_knight.file == black_king.file
                and abs(black_knight.rank - black_king.rank) < selected_piece.rank
            ):
                black_knight.is_pinned = True
            else:
                black_knight.is_pinned = False
        for black_bishop in black_bishops:
            if (
                black_bishop.file == black_king.file
                and abs(black_bishop.rank - black_king.rank) < selected_piece.rank
            ):
                black_bishop.is_pinned = True
            else:
                black_bishop.is_pinned = False
        for black_rook in black_rooks:
            if (
                black_rook.file == black_king.file
                and abs(black_king.rank - selected_piece.rank) < black_rook.rank
            ):
                black_rook.is_pinned = True
            else:
                black_rook.is_pinned = False
        for black_queen in black_queens:
            if (
                black_queen.file == black_king.file
                and abs(black_king.rank - selected_piece.rank) < black_queen.rank
            ):
                black_queen.is_pinned = True
            else:
                black_queen.is_pinned = False
    else:
        for white_knight in white_knights:
            if (
                white_knight.file == white_king.file
                and abs(white_knight.rank - white_king.rank) < selected_piece.rank
            ):
                white_knight.is_pinned = True
            else:
                white_knight.is_pinned = False
        for white_bishop in white_bishops:
            if (
                white_bishop.file == white_king.file
                and abs(white_bishop.rank - white_king.rank) < selected_piece.rank
            ):
                white_bishop.is_pinned = True
            else:
                white_bishop.is_pinned = False
        for white_rook in white_rooks:
            if (
                white_rook.file == white_king.file
                and abs(white_king.rank - selected_piece.rank) < white_rook.rank
            ):
                white_rook.is_pinned = True
            else:
                white_rook.is_pinned = False
        for white_queen in white_queens:
            if (
                white_queen.file == white_king.file
                and abs(white_king.rank - selected_piece.rank) < white_queen.rank
            ):
                white_queen.is_pinned = True
            else:
                white_queen.is_pinned = False


def check_diag_pin(
    selected_piece: Piece,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    is_playing_white: bool,
):
    if is_playing_white:
        for black_pawn in black_pawns:
            if (
                abs(black_pawn.rank - selected_piece.rank)
                == abs(black_pawn.file - selected_piece.file)
                and abs(black_pawn.rank - black_king.rank)
                == abs(black_pawn.file - black_king.file)
                and (
                    abs(black_pawn.rank - black_king.rank)
                    < abs(black_pawn.rank - selected_piece.rank)
                    and abs(black_pawn.file - black_king.file)
                    < abs(black_pawn.file - selected_piece.file)
                )
            ):
                black_pawn.is_pinned = True
        for black_knight in black_knights:
            if (
                abs(black_knight.rank - selected_piece.rank)
                == abs(black_knight.file - selected_piece.file)
                and abs(black_knight.rank - black_king.rank)
                == abs(black_knight.file - black_king.file)
                and (
                    abs(black_knight.rank - black_king.rank)
                    < abs(black_knight.rank - selected_piece.rank)
                    and abs(black_knight.file - black_king.file)
                    < abs(black_knight.file - selected_piece.file)
                )
            ):
                black_knight.is_pinned = True
        for black_bishop in black_bishops:
            if (
                abs(black_bishop.rank - selected_piece.rank)
                == abs(black_bishop.file - selected_piece.file)
                and abs(black_bishop.rank - black_king.rank)
                == abs(black_bishop.file - black_king.file)
                and (
                    abs(black_bishop.rank - black_king.rank)
                    < abs(black_bishop.rank - selected_piece.rank)
                    and abs(black_bishop.file - black_king.file)
                    < abs(black_bishop.file - selected_piece.file)
                )
            ):
                black_bishop.is_pinned = True
        for black_rook in black_rooks:
            if (
                abs(black_rook.rank - selected_piece.rank)
                == abs(black_rook.file - selected_piece.file)
                and abs(black_rook.rank - black_king.rank)
                == abs(black_rook.file - black_king.file)
                and (
                    abs(black_rook.rank - black_king.rank)
                    < abs(black_rook.rank - selected_piece.rank)
                    and abs(black_rook.file - black_king.file)
                    < abs(black_rook.file - selected_piece.file)
                )
            ):
                black_rook.is_pinned = True
        for black_queen in black_queens:
            if (
                abs(black_queen.rank - selected_piece.rank)
                == abs(black_queen.file - selected_piece.file)
                and abs(black_queen.rank - black_king.rank)
                == abs(black_queen.file - black_king.file)
                and (
                    abs(black_queen.rank - black_king.rank)
                    < abs(black_queen.rank - selected_piece.rank)
                    and abs(black_queen.file - black_king.file)
                    < abs(black_queen.file - selected_piece.file)
                )
            ):
                black_queen.is_pinned = True
    else:
        for white_pawn in white_pawns:
            if (
                abs(white_pawn.rank - selected_piece.rank)
                == abs(white_pawn.file - selected_piece.file)
                and abs(white_pawn.rank - white_king.rank)
                == abs(white_pawn.file - white_king.file)
                and (
                    abs(white_pawn.rank - white_king.rank)
                    < abs(white_pawn.rank - selected_piece.rank)
                    and abs(white_pawn.file - white_king.file)
                    < abs(white_pawn.file - selected_piece.file)
                )
            ):
                white_pawn.is_pinned = True
        for white_knight in white_knights:
            if (
                abs(white_knight.rank - selected_piece.rank)
                == abs(white_knight.file - selected_piece.file)
                and abs(white_knight.rank - white_king.rank)
                == abs(white_knight.file - white_king.file)
                and (
                    abs(white_knight.rank - white_king.rank)
                    < abs(white_knight.rank - selected_piece.rank)
                    and abs(white_knight.file - white_king.file)
                    < abs(white_knight.file - selected_piece.file)
                )
            ):
                white_knight.is_pinned = True
        for white_bishop in white_bishops:
            if (
                abs(white_bishop.rank - selected_piece.rank)
                == abs(white_bishop.file - selected_piece.file)
                and abs(white_bishop.rank - white_king.rank)
                == abs(white_bishop.file - white_king.file)
                and (
                    abs(white_bishop.rank - white_king.rank)
                    < abs(white_bishop.rank - selected_piece.rank)
                    and abs(white_bishop.file - white_king.file)
                    < abs(white_bishop.file - selected_piece.file)
                )
            ):
                white_bishop.is_pinned = True
        for white_rook in white_rooks:
            if (
                abs(white_rook.rank - selected_piece.rank)
                == abs(white_rook.file - selected_piece.file)
                and abs(white_rook.rank - white_king.rank)
                == abs(white_rook.file - white_king.file)
                and (
                    abs(white_rook.rank - white_king.rank)
                    < abs(white_rook.rank - selected_piece.rank)
                    and abs(white_rook.file - white_king.file)
                    < abs(white_rook.file - selected_piece.file)
                )
            ):
                white_rook.is_pinned = True
        for white_queen in white_queens:
            if (
                abs(white_queen.rank - selected_piece.rank)
                == abs(white_queen.file - selected_piece.file)
                and abs(white_queen.rank - white_king.rank)
                == abs(white_queen.file - white_king.file)
                and (
                    abs(white_queen.rank - white_king.rank)
                    < abs(white_queen.rank - selected_piece.rank)
                    and abs(white_queen.file - white_king.file)
                    < abs(white_queen.file - selected_piece.file)
                )
            ):
                white_queen.is_pinned = True


def draw_promote_modal(screen: pg.Surface, promoting_pawn: Pawn):
    overlay = pg.Surface(screen.get_size(), pg.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    screen.blit(overlay, (0, 0))

    box = pg.Rect(0, 0, 250, 70)
    box.center = screen.get_rect().center
    pg.draw.rect(screen, (45, 48, 62), box, border_radius=8)

    knight = pg.image.load(
        "assets/w_knight_png_128px.png"
        if promoting_pawn.is_white_piece
        else "assets/b_knight_png_128px.png"
    ).convert_alpha()
    knight = pg.transform.scale(knight, (50, 50))
    knight_rect = knight.get_rect(left=box.left + 10, top=box.top + 10)
    screen.blit(knight, knight_rect)
    bishop = pg.image.load(
        "assets/w_bishop_png_128px.png"
        if promoting_pawn.is_white_piece
        else "assets/b_bishop_png_128px.png"
    ).convert_alpha()
    bishop = pg.transform.scale(bishop, (50, 50))
    bishop_rect = bishop.get_rect(left=box.left + 20 + 50, top=box.top + 10)
    screen.blit(bishop, bishop_rect)
    rook = pg.image.load(
        "assets/w_rook_png_128px.png"
        if promoting_pawn.is_white_piece
        else "assets/b_rook_png_128px.png"
    ).convert_alpha()
    rook = pg.transform.scale(rook, (50, 50))
    rook_rect = rook.get_rect(left=box.left + 30 + 100, top=box.top + 10)
    screen.blit(rook, rook_rect)
    queen = pg.image.load(
        "assets/w_queen_png_128px.png"
        if promoting_pawn.is_white_piece
        else "assets/b_queen_png_128px.png"
    ).convert_alpha()
    queen = pg.transform.scale(queen, (50, 50))
    queen_rect = queen.get_rect(left=box.left + 40 + 150, top=box.top + 10)
    screen.blit(queen, queen_rect)
    return knight_rect, bishop_rect, rook_rect, queen_rect


def check_blocked(
    is_blocking: bool,
    is_check: bool,
    is_playing_white: bool,
    is_player_turn: bool,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    white_king: King,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
    black_king: King,
    checking_piece: TakeablePiece,
):
    if is_player_turn:
        if is_playing_white:
            if checking_piece.file == white_king.file:
                for white_pawn in white_pawns:
                    if (
                        abs(white_pawn.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_pawn.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_knight in white_knights:
                    if (
                        abs(white_knight.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_knight.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_bishop in white_bishops:
                    if (
                        abs(white_bishop.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_bishop.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_rook in white_rooks:
                    if (
                        abs(white_rook.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_rook.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_queen in white_queens:
                    if (
                        abs(white_queen.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_queen.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
            elif checking_piece.rank == white_king.rank:
                for white_pawn in white_pawns:
                    if (
                        abs(white_pawn.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_pawn.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_knight in white_knights:
                    if (
                        abs(white_knight.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_knight.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_bishop in white_bishops:
                    if (
                        abs(white_bishop.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_bishop.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_rook in white_rooks:
                    if (
                        abs(white_rook.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_rook.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_queen in white_queens:
                    if (
                        abs(white_queen.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_queen.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
            else:
                for white_pawn in white_pawns:
                    if (
                        abs(white_pawn.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_pawn.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_pawn.rank - checking_piece.rank)
                        == abs(white_pawn.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_knight in white_knights:
                    if (
                        abs(white_knight.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_knight.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_knight.rank - checking_piece.rank)
                        == abs(white_knight.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_bishop in white_bishops:
                    if (
                        abs(white_bishop.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_bishop.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_bishop.rank - checking_piece.rank)
                        == abs(white_bishop.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_rook in white_rooks:
                    if (
                        abs(white_rook.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_rook.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_rook.rank - checking_piece.rank)
                        == abs(white_rook.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_queen in white_queens:
                    if (
                        abs(white_queen.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_queen.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_queen.rank - checking_piece.rank)
                        == abs(white_queen.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
        else:
            if checking_piece.file == black_king.file:
                for black_pawn in black_pawns:
                    if (
                        abs(black_pawn.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_pawn.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_knight in black_knights:
                    if (
                        abs(black_knight.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_knight.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_bishop in black_bishops:
                    if (
                        abs(black_bishop.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_bishop.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_rook in black_rooks:
                    if (
                        abs(black_rook.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_rook.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_queen in black_queens:
                    if (
                        abs(black_queen.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_queen.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
            elif checking_piece.rank == black_king.rank:
                for black_pawn in black_pawns:
                    if (
                        abs(black_pawn.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_pawn.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_knight in black_knights:
                    if (
                        abs(black_knight.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_knight.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_bishop in black_bishops:
                    if (
                        abs(black_bishop.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_bishop.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_rook in black_rooks:
                    if (
                        abs(black_rook.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_rook.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_queen in black_queens:
                    if (
                        abs(black_queen.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_queen.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
            else:
                for black_pawn in black_pawns:
                    if (
                        abs(black_pawn.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_pawn.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_pawn.rank - checking_piece.rank)
                        == abs(black_pawn.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_knight in black_knights:
                    if (
                        abs(black_knight.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_knight.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_knight.rank - checking_piece.rank)
                        == abs(black_knight.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_bishop in black_bishops:
                    if (
                        abs(black_bishop.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_bishop.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_bishop.rank - checking_piece.rank)
                        == abs(black_bishop.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_rook in black_rooks:
                    if (
                        abs(black_rook.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_rook.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_rook.rank - checking_piece.rank)
                        == abs(black_rook.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_queen in black_queens:
                    if (
                        abs(black_queen.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_queen.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_queen.rank - checking_piece.rank)
                        == abs(black_queen.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
    else:
        if is_playing_white:
            if checking_piece.file == black_king.file:
                for black_pawn in black_pawns:
                    if (
                        abs(black_pawn.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_pawn.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_knight in black_knights:
                    if (
                        abs(black_knight.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_knight.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_bishop in black_bishops:
                    if (
                        abs(black_bishop.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_bishop.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_rook in black_rooks:
                    if (
                        abs(black_rook.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_rook.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_queen in black_queens:
                    if (
                        abs(black_queen.rank - checking_piece.rank)
                        > abs(black_king.rank - checking_piece.rank)
                        and black_king.rank < checking_piece.rank
                        or abs(black_queen.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and black_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
            elif checking_piece.rank == black_king.rank:
                for black_pawn in black_pawns:
                    if (
                        abs(black_pawn.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_pawn.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_knight in black_knights:
                    if (
                        abs(black_knight.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_knight.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_bishop in black_bishops:
                    if (
                        abs(black_bishop.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_bishop.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_rook in black_rooks:
                    if (
                        abs(black_rook.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_rook.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_queen in black_queens:
                    if (
                        abs(black_queen.file - checking_piece.file)
                        > abs(black_king.file - checking_piece.file)
                        and black_king.file < checking_piece.file
                        or abs(black_queen.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and black_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
            else:
                for black_pawn in black_pawns:
                    if (
                        abs(black_pawn.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_pawn.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_pawn.rank - checking_piece.rank)
                        == abs(black_pawn.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_knight in black_knights:
                    if (
                        abs(black_knight.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_knight.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_knight.rank - checking_piece.rank)
                        == abs(black_knight.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_bishop in black_bishops:
                    if (
                        abs(black_bishop.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_bishop.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_bishop.rank - checking_piece.rank)
                        == abs(black_bishop.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_rook in black_rooks:
                    if (
                        abs(black_rook.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_rook.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_rook.rank - checking_piece.rank)
                        == abs(black_rook.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for black_queen in black_queens:
                    if (
                        abs(black_queen.rank - checking_piece.rank)
                        < abs(black_king.rank - checking_piece.rank)
                        and abs(black_queen.file - checking_piece.file)
                        < abs(black_king.file - checking_piece.file)
                        and abs(black_queen.rank - checking_piece.rank)
                        == abs(black_queen.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
        else:
            if checking_piece.file == white_king.file:
                for white_pawn in white_pawns:
                    if (
                        abs(white_pawn.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_pawn.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_knight in white_knights:
                    if (
                        abs(white_knight.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_knight.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_bishop in white_bishops:
                    if (
                        abs(white_bishop.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_bishop.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_rook in white_rooks:
                    if (
                        abs(white_rook.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_rook.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_queen in white_queens:
                    if (
                        abs(white_queen.rank - checking_piece.rank)
                        > abs(white_king.rank - checking_piece.rank)
                        and white_king.rank < checking_piece.rank
                        or abs(white_queen.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and white_king.rank > checking_piece.rank
                    ):
                        is_check = False
                        is_blocking = True
                        continue
            elif checking_piece.rank == white_king.rank:
                for white_pawn in white_pawns:
                    if (
                        abs(white_pawn.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_pawn.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_knight in white_knights:
                    if (
                        abs(white_knight.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_knight.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_bishop in white_bishops:
                    if (
                        abs(white_bishop.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_bishop.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_rook in white_rooks:
                    if (
                        abs(white_rook.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_rook.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_queen in white_queens:
                    if (
                        abs(white_queen.file - checking_piece.file)
                        > abs(white_king.file - checking_piece.file)
                        and white_king.file < checking_piece.file
                        or abs(white_queen.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and white_king.file > checking_piece.file
                    ):
                        is_check = False
                        is_blocking = True
                        continue
            else:
                for white_pawn in white_pawns:
                    if (
                        abs(white_pawn.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_pawn.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_pawn.rank - checking_piece.rank)
                        == abs(white_pawn.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_knight in white_knights:
                    if (
                        abs(white_knight.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_knight.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_knight.rank - checking_piece.rank)
                        == abs(white_knight.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_bishop in white_bishops:
                    if (
                        abs(white_bishop.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_bishop.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_bishop.rank - checking_piece.rank)
                        == abs(white_bishop.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_rook in white_rooks:
                    if (
                        abs(white_rook.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_rook.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_rook.rank - checking_piece.rank)
                        == abs(white_rook.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
                for white_queen in white_queens:
                    if (
                        abs(white_queen.rank - checking_piece.rank)
                        < abs(white_king.rank - checking_piece.rank)
                        and abs(white_queen.file - checking_piece.file)
                        < abs(white_king.file - checking_piece.file)
                        and abs(white_queen.rank - checking_piece.rank)
                        == abs(white_queen.file - checking_piece.file)
                    ):
                        is_check = False
                        is_blocking = True
                        continue
    return is_check, is_blocking


def main():
    # todo cant castle if under check
    pg.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    selected_piece: None | Piece = None
    game_running = True
    is_check = False
    is_checkmate = False
    # is_playing_white = random.choice([True, False])
    # is_player_turn = is_playing_white
    is_playing_white = True
    is_player_turn = is_playing_white

    squares = Squares(is_playing_white)
    white_pawns = WhitePawns(is_playing_white)
    white_knights = WhiteKnights(is_playing_white)
    white_bishops = WhiteBishops(is_playing_white)
    white_rooks = WhiteRooks(is_playing_white)
    white_queens = WhiteQueens(is_playing_white)
    white_king = King(
        image_file="assets/w_king_png_128px.png",
        file=5,
        rank=1 if is_playing_white else 8,
        is_playing_white=is_playing_white,
    )
    black_pawns = BlackPawns(is_playing_white)
    black_knights = BlackKnights(is_playing_white)
    black_bishops = BlackBishops(is_playing_white)
    black_rooks = BlackRooks(is_playing_white)
    black_queens = BlackQueens(is_playing_white)
    black_king = King(
        image_file="assets/b_king_png_128px.png",
        file=5,
        rank=8 if is_playing_white else 1,
        is_playing_white=is_playing_white,
    )
    in_check_allowed_moves: list[tuple[Piece, tuple[int, int]]] = []
    display_promotion_modal = False
    promoting_piece: Pawn | None = None
    promotion_modal_rects: tuple[pg.Rect, pg.Rect, pg.Rect, pg.Rect] | None = None
    while game_running:
        for event in pg.event.get():
            if event.type == pg.MOUSEBUTTONDOWN:
                if (
                    display_promotion_modal
                    and event.button == 1
                    and promotion_modal_rects is not None
                ):
                    for (
                        promotion_modal_piece_i,
                        promotion_modal_piece_rect,
                    ) in enumerate(promotion_modal_rects):
                        if promotion_modal_piece_rect.collidepoint(event.pos):
                            assert promoting_piece is not None
                            display_promotion_modal = False
                            match promotion_modal_piece_i:
                                case 0:
                                    if promoting_piece.is_white_piece:
                                        white_pawns.remove(promoting_piece)
                                        white_knights.add(
                                            Knight(
                                                white_knights,
                                                image_file="assets/w_knight_png_128px.png",
                                                file=promoting_piece.file,
                                                rank=promoting_piece.rank,
                                                is_playing_white=is_playing_white,
                                            )
                                        )
                                    else:
                                        black_pawns.remove(promoting_piece)
                                        black_knights.add(
                                            Knight(
                                                black_knights,
                                                image_file="assets/b_knight_png_128px.png",
                                                file=promoting_piece.file,
                                                rank=promoting_piece.rank,
                                                is_playing_white=is_playing_white,
                                            )
                                        )
                                case 1:
                                    if promoting_piece.is_white_piece:
                                        white_pawns.remove(promoting_piece)
                                        white_bishops.add(
                                            Bishop(
                                                white_bishops,
                                                image_file="assets/w_bishop_png_128px.png",
                                                file=promoting_piece.file,
                                                rank=promoting_piece.rank,
                                                is_playing_white=is_playing_white,
                                            )
                                        )
                                    else:
                                        black_pawns.remove(promoting_piece)
                                        black_bishops.add(
                                            Bishop(
                                                black_bishops,
                                                image_file="assets/b_bishop_png_128px.png",
                                                file=promoting_piece.file,
                                                rank=promoting_piece.rank,
                                                is_playing_white=is_playing_white,
                                            )
                                        )
                                case 2:
                                    if promoting_piece.is_white_piece:
                                        white_pawns.remove(promoting_piece)
                                        white_rooks.add(
                                            Rook(
                                                white_rooks,
                                                image_file="assets/w_rook_png_128px.png",
                                                file=promoting_piece.file,
                                                rank=promoting_piece.rank,
                                                is_playing_white=is_playing_white,
                                            )
                                        )
                                    else:
                                        black_pawns.remove(promoting_piece)
                                        black_rooks.add(
                                            Rook(
                                                black_rooks,
                                                image_file="assets/b_rook_png_128px.png",
                                                file=promoting_piece.file,
                                                rank=promoting_piece.rank,
                                                is_playing_white=is_playing_white,
                                            )
                                        )
                                case 3:
                                    if promoting_piece.is_white_piece:
                                        white_pawns.remove(promoting_piece)
                                        white_queens.add(
                                            Queen(
                                                white_queens,
                                                image_file="assets/w_queen_png_128px.png",
                                                file=promoting_piece.file,
                                                rank=promoting_piece.rank,
                                                is_playing_white=is_playing_white,
                                            )
                                        )
                                    else:
                                        black_pawns.remove(promoting_piece)
                                        black_queens.add(
                                            Queen(
                                                black_queens,
                                                image_file="assets/b_queen_png_128px.png",
                                                file=promoting_piece.file,
                                                rank=promoting_piece.rank,
                                                is_playing_white=is_playing_white,
                                            )
                                        )
                                case _:
                                    pass
                elif not is_checkmate:
                    if selected_piece:
                        if is_player_turn:
                            if is_playing_white:
                                if not (
                                    selected_piece in white_pawns
                                    or selected_piece in white_knights
                                    or selected_piece in white_bishops
                                    or selected_piece in white_rooks
                                    or selected_piece in white_queens
                                    or isinstance(selected_piece, King)
                                    and not selected_piece.is_playing_white
                                ):
                                    print("choose white pieces only")
                                    selected_piece = None
                                    continue
                            else:
                                if not (
                                    selected_piece in black_pawns
                                    or selected_piece in black_knights
                                    or selected_piece in black_bishops
                                    or selected_piece in black_rooks
                                    or selected_piece in black_queens
                                    or isinstance(selected_piece, King)
                                    and selected_piece.is_playing_white
                                ):
                                    print("choose black pieces only")
                                    selected_piece = None
                                    continue
                        else:
                            if is_playing_white:
                                if not (
                                    selected_piece in black_pawns
                                    or selected_piece in black_knights
                                    or selected_piece in black_bishops
                                    or selected_piece in black_rooks
                                    or selected_piece in black_queens
                                    or isinstance(selected_piece, King)
                                    and selected_piece.is_playing_white
                                ):
                                    print("choose black pieces only")
                                    selected_piece = None
                                    continue
                            else:
                                if not (
                                    selected_piece in white_pawns
                                    or selected_piece in white_knights
                                    or selected_piece in white_bishops
                                    or selected_piece in white_rooks
                                    or selected_piece in white_queens
                                    or isinstance(selected_piece, King)
                                    and selected_piece.is_playing_white
                                ):
                                    print("choose white pieces only")
                                    selected_piece = None
                                    continue
                        if (
                            isinstance(
                                selected_piece, (Pawn, Knight, Bishop, Rook, Queen)
                            )
                            and selected_piece.is_pinned
                        ):
                            selected_piece = None
                            continue
                        move_file: int = 0
                        move_rank: int = 0
                        for square in squares:
                            if square.rect.collidepoint(event.pos):
                                move_file = square.file
                                move_rank = square.rank
                                break

                        if is_check:
                            if selected_piece not in [
                                in_check_allowed_move[0]
                                for in_check_allowed_move in in_check_allowed_moves
                            ] or (move_file, move_rank) not in [
                                in_check_allowed_move[1]
                                for in_check_allowed_move in in_check_allowed_moves
                            ]:
                                selected_piece = None
                                continue
                            else:
                                not_allowed_move = False
                                for (
                                    saving_piece,
                                    in_check_allowed_move,
                                ) in in_check_allowed_moves:
                                    if (
                                        selected_piece == saving_piece
                                        and (move_file, move_rank)
                                        != in_check_allowed_move
                                    ):
                                        selected_piece = None
                                        not_allowed_move = True
                                        break
                                if not_allowed_move:
                                    continue
                            assert selected_piece is not None

                        is_taking, taken_piece, taken_piece_group = check_is_taking(
                            black_pawns,
                            black_knights,
                            black_bishops,
                            black_rooks,
                            black_queens,
                            white_pawns,
                            white_knights,
                            white_bishops,
                            white_rooks,
                            white_queens,
                            is_playing_white,
                            move_file,
                            move_rank,
                        )
                        if (
                            is_taking
                            and selected_piece.allowed_take(move_file, move_rank)
                            and taken_piece_group is not None
                            and taken_piece is not None
                        ):
                            match (taken_piece_group, taken_piece):
                                case (BlackPawns(), Pawn()):
                                    taken_piece_group.remove(taken_piece)
                                case (BlackKnights(), Knight()):
                                    taken_piece_group.remove(taken_piece)
                                case (BlackBishops(), Bishop()):
                                    taken_piece_group.remove(taken_piece)
                                case (BlackRooks(), Rook()):
                                    taken_piece_group.remove(taken_piece)
                                case (BlackQueens(), Queen()):
                                    taken_piece_group.remove(taken_piece)
                                case (WhitePawns(), Pawn()):
                                    taken_piece_group.remove(taken_piece)
                                case (WhiteKnights(), Knight()):
                                    taken_piece_group.remove(taken_piece)
                                case (WhiteBishops(), Bishop()):
                                    taken_piece_group.remove(taken_piece)
                                case (WhiteRooks(), Rook()):
                                    taken_piece_group.remove(taken_piece)
                                case (WhiteQueens(), Queen()):
                                    taken_piece_group.remove(taken_piece)
                                case _:
                                    pass
                            selected_piece.move(move_file, move_rank, is_playing_white)
                            is_player_turn = not is_player_turn
                        elif selected_piece.allowed_move(move_file, move_rank):
                            is_moving_occupied = check_moving_occupied(
                                white_pawns,
                                white_knights,
                                white_bishops,
                                white_rooks,
                                white_queens,
                                white_king,
                                black_pawns,
                                black_knights,
                                black_bishops,
                                black_rooks,
                                black_queens,
                                black_king,
                                is_playing_white,
                                event,
                            )
                            if is_moving_occupied:
                                print(
                                    f"piece ({selected_piece.file}, {selected_piece.rank}) tried to moved to occupied square ({move_file}, {move_rank})"
                                )
                                selected_piece = None
                                continue

                            if (
                                isinstance(selected_piece, King)
                                and abs(move_file - selected_piece.file) == 2
                            ):
                                is_blocked = False
                                if selected_piece.file < move_file:
                                    if is_playing_white:
                                        for white_pawn in white_pawns:
                                            if (
                                                white_pawn.file == 6
                                                and white_pawn.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for white_knight in white_knights:
                                            if (
                                                white_knight.file == 6
                                                and white_knight.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for white_bishop in white_bishops:
                                            if (
                                                white_bishop.file == 6
                                                and white_bishop.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for white_queen in white_queens:
                                            if (
                                                white_queen.file == 6
                                                and white_queen.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for white_rook in white_rooks:
                                            if (
                                                white_rook.file == 8
                                                and white_rook.first_move
                                            ):
                                                white_rook.move(6, 1, is_playing_white)
                                                break
                                            elif (
                                                white_rook.file == 6
                                                and white_rook.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                    else:
                                        for black_pawn in black_pawns:
                                            if (
                                                black_pawn.file == 6
                                                and black_pawn.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for black_knight in black_knights:
                                            if (
                                                black_knight.file == 6
                                                and black_knight.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for black_bishop in black_bishops:
                                            if (
                                                black_bishop.file == 6
                                                and black_bishop.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for black_queen in black_queens:
                                            if (
                                                black_queen.file == 6
                                                and black_queen.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for black_rook in black_rooks:
                                            if (
                                                black_rook.file == 8
                                                and black_rook.first_move
                                            ):
                                                black_rook.move(6, 8, is_playing_white)
                                                break
                                            elif (
                                                black_rook.file == 6
                                                and black_rook.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                elif selected_piece.file > move_file:
                                    if is_playing_white:
                                        for white_pawn in white_pawns:
                                            if (
                                                white_pawn.file == 4
                                                and white_pawn.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for white_knight in white_knights:
                                            if (
                                                white_knight.file == 4
                                                and white_knight.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for white_bishop in white_bishops:
                                            if (
                                                white_bishop.file == 4
                                                and white_bishop.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for white_queen in white_queens:
                                            if (
                                                white_queen.file == 4
                                                and white_queen.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for white_rook in white_rooks:
                                            if (
                                                white_rook.file == 1
                                                and white_rook.first_move
                                            ):
                                                white_rook.move(4, 1, is_playing_white)
                                                break
                                            elif (
                                                white_rook.file == 4
                                                and white_rook.rank == 1
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                        if is_blocked:
                                            continue
                                    else:
                                        for black_pawn in black_pawns:
                                            if (
                                                black_pawn.file == 4
                                                and black_pawn.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for black_knight in black_knights:
                                            if (
                                                black_knight.file == 4
                                                and black_knight.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for black_bishop in black_bishops:
                                            if (
                                                black_bishop.file == 4
                                                and black_bishop.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for black_queen in black_queens:
                                            if (
                                                black_queen.file == 4
                                                and black_queen.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                                break
                                        if is_blocked:
                                            continue
                                        for black_rook in black_rooks:
                                            if (
                                                black_rook.file == 8
                                                and black_rook.first_move
                                            ):
                                                black_rook.move(4, 8, is_playing_white)
                                                break
                                            elif (
                                                black_rook.file == 4
                                                and black_rook.rank == 8
                                            ):
                                                selected_piece = None
                                                is_blocked = True
                                        if is_blocked:
                                            continue

                            is_moving_blocked = False
                            if isinstance(selected_piece, (Bishop, Queen)):
                                is_moving_blocked = check_diag(
                                    is_moving_blocked,
                                    selected_piece,
                                    black_pawns,
                                    black_knights,
                                    black_bishops,
                                    black_rooks,
                                    black_queens,
                                    black_king,
                                    white_pawns,
                                    white_knights,
                                    white_bishops,
                                    white_rooks,
                                    white_queens,
                                    white_king,
                                    is_playing_white,
                                    move_file,
                                    move_rank,
                                )

                            if isinstance(selected_piece, (Rook, Queen)):
                                if selected_piece.file == move_file:
                                    is_moving_blocked = check_vertical(
                                        is_moving_blocked,
                                        selected_piece,
                                        white_pawns,
                                        white_knights,
                                        white_bishops,
                                        white_rooks,
                                        white_queens,
                                        white_king,
                                        black_pawns,
                                        black_knights,
                                        black_bishops,
                                        black_rooks,
                                        black_queens,
                                        black_king,
                                        is_playing_white,
                                        move_file,
                                        move_rank,
                                    )

                                if selected_piece.rank == move_rank:
                                    is_moving_blocked = check_horizontal(
                                        is_moving_blocked,
                                        selected_piece,
                                        white_pawns,
                                        white_knights,
                                        white_bishops,
                                        white_rooks,
                                        white_queens,
                                        white_king,
                                        black_pawns,
                                        black_knights,
                                        black_bishops,
                                        black_rooks,
                                        black_queens,
                                        black_king,
                                        is_playing_white,
                                        move_file,
                                        move_rank,
                                    )

                            if is_moving_blocked:
                                print(
                                    f"piece ({selected_piece.file}, {selected_piece.rank}) tried to move across pieces"
                                )
                                selected_piece = None
                                continue

                            if (
                                isinstance(selected_piece, Pawn)
                                and abs(selected_piece.rank - move_rank) > 1
                                and selected_piece.first_move
                            ):
                                if is_playing_white:
                                    for white_pawn in white_pawns:
                                        if white_pawn.rank == move_rank and (
                                            white_pawn.file - 1 == move_file
                                            or white_pawn.file + 1 == move_file
                                        ):
                                            selected_piece.is_en_passant = True
                                else:
                                    for black_pawn in black_pawns:
                                        if black_pawn.rank == move_rank and (
                                            black_pawn.file - 1 == move_file
                                            or black_pawn.file + 1 == move_file
                                        ):
                                            selected_piece.is_en_passant = True
                            print(
                                f"moving ({selected_piece.file}, {selected_piece.rank}) to ({move_file}, {move_rank})"
                            )
                            selected_piece.move(move_file, move_rank, is_playing_white)
                            is_player_turn = not is_player_turn
                        else:
                            print(
                                f"piece ({selected_piece.file}, {selected_piece.rank}) tried to move to ({move_file}, {move_rank})"
                            )
                        if isinstance(selected_piece, (Bishop, Queen)):
                            check_diag_pin(
                                selected_piece,
                                black_pawns,
                                black_knights,
                                black_bishops,
                                black_rooks,
                                black_queens,
                                black_king,
                                white_pawns,
                                white_knights,
                                white_bishops,
                                white_rooks,
                                white_queens,
                                white_king,
                                is_playing_white,
                            )
                        elif isinstance(selected_piece, (Rook, Queen)):
                            if (
                                move_file == selected_piece.file
                                and move_file == black_king.file
                            ):
                                check_vertical_pin(
                                    selected_piece,
                                    black_knights,
                                    black_bishops,
                                    black_rooks,
                                    black_queens,
                                    black_king,
                                    white_knights,
                                    white_bishops,
                                    white_rooks,
                                    white_queens,
                                    white_king,
                                    is_playing_white,
                                )
                            elif (
                                move_rank == selected_piece.rank
                                and move_rank == black_king.rank
                            ):
                                check_horizontal_pin(
                                    selected_piece,
                                    black_pawns,
                                    black_knights,
                                    black_bishops,
                                    black_rooks,
                                    black_queens,
                                    black_king,
                                    white_pawns,
                                    white_knights,
                                    white_bishops,
                                    white_rooks,
                                    white_queens,
                                    white_king,
                                    is_playing_white,
                                )
                        selected_piece = None
                        is_check, checking_piece = check_is_check(
                            is_check,
                            white_pawns,
                            white_knights,
                            white_bishops,
                            white_rooks,
                            white_queens,
                            black_king,
                            black_pawns,
                            black_knights,
                            black_bishops,
                            black_rooks,
                            black_queens,
                            white_king,
                            is_playing_white,
                        )
                        for white_pawn in white_pawns:
                            if white_pawn.rank == 8:
                                display_promotion_modal = True
                                promoting_piece = white_pawn
                                break
                        for black_pawn in black_pawns:
                            if black_pawn.rank == 1:
                                display_promotion_modal = True
                                promoting_piece = black_pawn
                                break

                        if is_check and checking_piece is not None:
                            is_blocking = False
                            is_check, is_blocking = check_blocked(
                                is_blocking,
                                is_check,
                                is_playing_white,
                                is_player_turn,
                                white_pawns,
                                white_knights,
                                white_bishops,
                                white_rooks,
                                white_queens,
                                white_king,
                                black_pawns,
                                black_knights,
                                black_bishops,
                                black_rooks,
                                black_queens,
                                black_king,
                                checking_piece,
                            )
                            if is_blocking:
                                continue
                            is_checkmate = True
                            if is_player_turn:
                                print("you're in check")
                            else:
                                print("opponent is in check")

                            is_checkmate, in_check_allowed_moves = (
                                check_take_checking_piece(
                                    is_checkmate,
                                    black_pawns,
                                    black_knights,
                                    black_bishops,
                                    black_rooks,
                                    black_queens,
                                    black_king,
                                    white_pawns,
                                    white_knights,
                                    white_bishops,
                                    white_rooks,
                                    white_queens,
                                    white_king,
                                    is_playing_white,
                                    in_check_allowed_moves,
                                    checking_piece,
                                )
                            )

                            if checking_piece.file == black_king.file:
                                is_checkmate, in_check_allowed_moves = (
                                    check_vertical_piece_blocking(
                                        black_pawns,
                                        black_knights,
                                        black_bishops,
                                        black_rooks,
                                        black_queens,
                                        black_king,
                                        white_pawns,
                                        white_knights,
                                        white_bishops,
                                        white_rooks,
                                        white_queens,
                                        white_king,
                                        is_playing_white,
                                        in_check_allowed_moves,
                                        checking_piece,
                                    )
                                )
                            elif checking_piece.rank == black_king.rank:
                                is_checkmate, in_check_allowed_moves = (
                                    check_horizontal_piece_blocking(
                                        black_pawns,
                                        black_knights,
                                        black_bishops,
                                        black_rooks,
                                        black_queens,
                                        black_king,
                                        white_pawns,
                                        white_knights,
                                        white_bishops,
                                        white_rooks,
                                        white_queens,
                                        white_king,
                                        is_playing_white,
                                        in_check_allowed_moves,
                                        checking_piece,
                                    )
                                )
                            else:
                                is_checkmate, in_check_allowed_moves = (
                                    check_diagonal_piece_blocking(
                                        black_pawns,
                                        black_knights,
                                        black_bishops,
                                        black_rooks,
                                        black_queens,
                                        black_king,
                                        white_pawns,
                                        white_knights,
                                        white_bishops,
                                        white_rooks,
                                        white_queens,
                                        white_king,
                                        is_playing_white,
                                        in_check_allowed_moves,
                                        checking_piece,
                                    )
                                )

                            king_moves = allowed_king_moves(
                                black_pawns,
                                black_knights,
                                black_bishops,
                                black_rooks,
                                black_queens,
                                black_king,
                                white_pawns,
                                white_knights,
                                white_bishops,
                                white_rooks,
                                white_queens,
                                white_king,
                                is_playing_white,
                            )
                            if len(king_moves) != 0:
                                is_checkmate = False
                            king_moves_shadow = king_moves
                            king_moves_shadow, in_check_allowed_moves = (
                                capturable_king_moves(
                                    white_pawns,
                                    white_knights,
                                    white_bishops,
                                    white_rooks,
                                    white_queens,
                                    white_king,
                                    black_pawns,
                                    black_knights,
                                    black_bishops,
                                    black_rooks,
                                    black_queens,
                                    black_king,
                                    is_playing_white,
                                    in_check_allowed_moves,
                                    king_moves,
                                    king_moves_shadow,
                                )
                            )
                            if len(king_moves_shadow) == 0:
                                is_checkmate = True
                            if is_checkmate:
                                if is_player_turn:
                                    print("opponent won")
                                else:
                                    print("you won")
                            else:
                                if is_player_turn:
                                    print("the opponent isnt checkmate")
                                else:
                                    print("you're not in checkmate")
                    else:
                        selected_piece = select_piece(
                            selected_piece,
                            white_pawns,
                            white_knights,
                            white_bishops,
                            white_rooks,
                            white_queens,
                            white_king,
                            black_pawns,
                            black_knights,
                            black_bishops,
                            black_rooks,
                            black_queens,
                            black_king,
                            is_player_turn,
                            is_playing_white,
                            event,
                        )
                        if selected_piece:
                            print(
                                f"piece at ({selected_piece.file}, {selected_piece.rank}) selected"
                            )
                        else:
                            print("no piece selected")
            if event.type == pg.QUIT:
                game_running = False
        squares.update()
        squares.draw(screen)
        white_pawns.update()
        white_pawns.draw(screen)
        white_knights.update()
        white_knights.draw(screen)
        white_bishops.update()
        white_bishops.draw(screen)
        white_rooks.update()
        white_rooks.draw(screen)
        white_queens.update()
        white_queens.draw(screen)
        screen.blit(white_king.image, white_king.rect)
        black_pawns.update()
        black_pawns.draw(screen)
        black_knights.update()
        black_knights.draw(screen)
        black_bishops.update()
        black_bishops.draw(screen)
        black_rooks.update()
        black_rooks.draw(screen)
        black_queens.update()
        black_queens.draw(screen)
        screen.blit(black_king.image, black_king.rect)
        if display_promotion_modal and promoting_piece is not None:
            promotion_modal_rects = draw_promote_modal(screen, promoting_piece)
        pg.display.flip()
    print("Goodbye!")
    pg.quit()


if __name__ == "__main__":
    main()
