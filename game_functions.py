import pygame as pg

from sprite_groups.bishop_group import BlackBishops, WhiteBishops
from sprite_groups.knight_group import BlackKnights, WhiteKnights
from sprite_groups.pawn_group import BlackPawns, WhitePawns
from sprite_groups.queen_group import BlackQueens, WhiteQueens
from sprite_groups.rook_group import BlackRooks, WhiteRooks
from sprites.bishop import Bishop
from sprites.king import King
from sprites.knight import Knight
from sprites.pawn import Pawn
from sprites.queen import Queen
from sprites.rook import Rook

from piece_types import PlayablePiece, TakeablePiece, TakeablePieceGroup


def select_piece(
    selected_piece: PlayablePiece | None,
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
    event: pg.event.Event,
) -> PlayablePiece | None:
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
    in_check_allowed_moves: list[tuple[PlayablePiece, tuple[int, int]]],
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


def handle_promotion_click_event(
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
    promoting_piece: Pawn,
    promotion_modal_rects: tuple[pg.Rect, pg.Rect, pg.Rect, pg.Rect],
    display_promotion_modal: bool,
    event: pg.event.Event,
):
    for (
        promotion_modal_piece_i,
        promotion_modal_piece_rect,
    ) in enumerate(promotion_modal_rects):
        if promotion_modal_piece_rect.collidepoint(event.pos):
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
    return display_promotion_modal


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
