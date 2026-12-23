import pygame as pg

from sprite_groups.bishop_group import BlackBishops, WhiteBishops
from sprite_groups.knight_group import BlackKnights, WhiteKnights
from sprite_groups.pawn_group import BlackPawns, WhitePawns
from sprite_groups.queen_group import BlackQueens, WhiteQueens
from sprite_groups.rook_group import BlackRooks, WhiteRooks
from sprites.bishop import Bishop
from sprites.king import King
from sprites.queen import Queen
from sprites.rook import Rook

from piece_types import PlayablePiece, TakeablePiece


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
    event: pg.event.Event,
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
    in_check_allowed_moves: list[tuple[PlayablePiece, tuple[int, int]]],
    checking_piece: TakeablePiece,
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
    in_check_allowed_moves: list[tuple[PlayablePiece, tuple[int, int]]],
    checking_piece: TakeablePiece,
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
    in_check_allowed_moves: list[tuple[PlayablePiece, tuple[int, int]]],
    checking_piece: TakeablePiece,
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


def check_horizontal_pin(
    selected_piece: PlayablePiece,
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
    selected_piece: PlayablePiece,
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
    selected_piece: PlayablePiece,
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
    in_check_allowed_moves: list[tuple[PlayablePiece, tuple[int, int]]],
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


def check_allowed_check_move(
    selected_piece: PlayablePiece,
    in_check_allowed_moves: list[tuple[PlayablePiece, tuple[int, int]]],
    move_file: int,
    move_rank: int,
):
    selected_piece_shadow = selected_piece
    if selected_piece not in [
        in_check_allowed_move[0] for in_check_allowed_move in in_check_allowed_moves
    ] or (move_file, move_rank) not in [
        in_check_allowed_move[1] for in_check_allowed_move in in_check_allowed_moves
    ]:
        selected_piece_shadow = None
        return
    else:
        for (
            saving_piece,
            in_check_allowed_move,
        ) in in_check_allowed_moves:
            if (
                selected_piece == saving_piece
                and (move_file, move_rank) != in_check_allowed_move
            ):
                selected_piece_shadow = None
    return selected_piece_shadow


def check_piece_check_blocking(
    selected_piece: PlayablePiece,
    move_file: int,
    is_playing_white: bool,
    white_pawns: WhitePawns,
    white_knights: WhiteKnights,
    white_bishops: WhiteBishops,
    white_rooks: WhiteRooks,
    white_queens: WhiteQueens,
    black_pawns: BlackPawns,
    black_knights: BlackKnights,
    black_bishops: BlackBishops,
    black_rooks: BlackRooks,
    black_queens: BlackQueens,
) -> PlayablePiece | None:
    selected_piece_shadow = selected_piece
    is_blocked = False
    if selected_piece.file < move_file:
        if is_playing_white:
            for white_pawn in white_pawns:
                if white_pawn.file == 6 and white_pawn.rank == 1:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for white_knight in white_knights:
                if white_knight.file == 6 and white_knight.rank == 1:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for white_bishop in white_bishops:
                if white_bishop.file == 6 and white_bishop.rank == 1:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for white_queen in white_queens:
                if white_queen.file == 6 and white_queen.rank == 1:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for white_rook in white_rooks:
                if white_rook.file == 8 and white_rook.first_move:
                    white_rook.move(6, 1, is_playing_white)
                    break
                elif white_rook.file == 6 and white_rook.rank == 1:
                    selected_piece_shadow = None
        else:
            for black_pawn in black_pawns:
                if black_pawn.file == 6 and black_pawn.rank == 8:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for black_knight in black_knights:
                if black_knight.file == 6 and black_knight.rank == 8:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for black_bishop in black_bishops:
                if black_bishop.file == 6 and black_bishop.rank == 8:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for black_queen in black_queens:
                if black_queen.file == 6 and black_queen.rank == 8:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for black_rook in black_rooks:
                if black_rook.file == 8 and black_rook.first_move:
                    black_rook.move(6, 8, is_playing_white)
                    break
                elif black_rook.file == 6 and black_rook.rank == 8:
                    selected_piece_shadow = None
    elif selected_piece.file > move_file:
        if is_playing_white:
            for white_pawn in white_pawns:
                if white_pawn.file == 4 and white_pawn.rank == 1:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for white_knight in white_knights:
                if white_knight.file == 4 and white_knight.rank == 1:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for white_bishop in white_bishops:
                if white_bishop.file == 4 and white_bishop.rank == 1:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for white_queen in white_queens:
                if white_queen.file == 4 and white_queen.rank == 1:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for white_rook in white_rooks:
                if white_rook.file == 1 and white_rook.first_move:
                    white_rook.move(4, 1, is_playing_white)
                    break
                elif white_rook.file == 4 and white_rook.rank == 1:
                    selected_piece_shadow = None
        else:
            for black_pawn in black_pawns:
                if black_pawn.file == 4 and black_pawn.rank == 8:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for black_knight in black_knights:
                if black_knight.file == 4 and black_knight.rank == 8:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for black_bishop in black_bishops:
                if black_bishop.file == 4 and black_bishop.rank == 8:
                    selected_piece_shadow = None
            if is_blocked:
                return selected_piece_shadow
            for black_queen in black_queens:
                if black_queen.file == 4 and black_queen.rank == 8:
                    selected_piece_shadow = None
                    return selected_piece_shadow
            for black_rook in black_rooks:
                if black_rook.file == 8 and black_rook.first_move:
                    black_rook.move(4, 8, is_playing_white)
                    break
                elif black_rook.file == 4 and black_rook.rank == 8:
                    selected_piece_shadow = None
    return selected_piece_shadow
