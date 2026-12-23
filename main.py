import random

import pygame as pg

from constants import HEIGHT, WIDTH
from game_functions import (
    check_is_taking,
    check_take_checking_piece,
    draw_promote_modal,
    handle_promotion_click_event,
    select_piece,
)
from piece_types import PlayablePiece
from rules import (
    allowed_king_moves,
    capturable_king_moves,
    check_allowed_check_move,
    check_blocked,
    check_diag,
    check_diag_pin,
    check_diagonal_piece_blocking,
    check_horizontal,
    check_horizontal_piece_blocking,
    check_horizontal_pin,
    check_is_check,
    check_moving_occupied,
    check_piece_check_blocking,
    check_vertical,
    check_vertical_piece_blocking,
    check_vertical_pin,
)
from sprite_groups.bishop_group import BlackBishops, WhiteBishops
from sprite_groups.knight_group import BlackKnights, WhiteKnights
from sprite_groups.pawn_group import BlackPawns, WhitePawns
from sprite_groups.queen_group import BlackQueens, WhiteQueens
from sprite_groups.rook_group import BlackRooks, WhiteRooks
from sprite_groups.square_group import Squares
from sprites.bishop import Bishop
from sprites.king import King
from sprites.knight import Knight
from sprites.pawn import Pawn
from sprites.queen import Queen
from sprites.rook import Rook


def main():
    # todo cant castle if under check
    pg.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    selected_piece: PlayablePiece | None = None
    game_running = True
    is_check = False
    is_checkmate = False
    is_playing_white = random.choice([True, False])
    is_player_turn = is_playing_white

    squares = Squares(is_playing_white)
    white_pawns: WhitePawns = WhitePawns(is_playing_white)
    white_knights: WhiteKnights = WhiteKnights(is_playing_white)
    white_bishops: WhiteBishops = WhiteBishops(is_playing_white)
    white_rooks: WhiteRooks = WhiteRooks(is_playing_white)
    white_queens: WhiteQueens = WhiteQueens(is_playing_white)
    white_king = King(
        image_file="assets/w_king_png_128px.png",
        file=5,
        rank=1 if is_playing_white else 8,
        is_playing_white=is_playing_white,
    )
    black_pawns: BlackPawns = BlackPawns(is_playing_white)
    black_knights: BlackKnights = BlackKnights(is_playing_white)
    black_bishops: BlackBishops = BlackBishops(is_playing_white)
    black_rooks: BlackRooks = BlackRooks(is_playing_white)
    black_queens: BlackQueens = BlackQueens(is_playing_white)
    black_king = King(
        image_file="assets/b_king_png_128px.png",
        file=5,
        rank=8 if is_playing_white else 1,
        is_playing_white=is_playing_white,
    )
    in_check_allowed_moves: list[tuple[PlayablePiece, tuple[int, int]]] = []
    display_promotion_modal: bool = False
    promoting_piece: Pawn | None = None
    promotion_modal_rects: tuple[pg.Rect, pg.Rect, pg.Rect, pg.Rect] | None = None
    while game_running:
        for event in pg.event.get():
            if event.type == pg.MOUSEBUTTONDOWN:
                if (
                    display_promotion_modal
                    and event.button == 1
                    and promotion_modal_rects is not None
                    and isinstance(promoting_piece, Pawn)
                ):
                    display_promotion_modal = handle_promotion_click_event(
                        is_playing_white,
                        white_pawns,
                        white_knights,
                        white_bishops,
                        white_rooks,
                        white_queens,
                        black_pawns,
                        black_knights,
                        black_bishops,
                        black_rooks,
                        black_queens,
                        promoting_piece,
                        promotion_modal_rects,
                        display_promotion_modal,
                        event,
                    )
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
                            selected_piece = check_allowed_check_move(
                                selected_piece,
                                in_check_allowed_moves,
                                move_file,
                                move_rank,
                            )
                            if not selected_piece:
                                continue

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
                                check_piece_check_blocking(
                                    selected_piece,
                                    move_file,
                                    is_playing_white,
                                    white_pawns,
                                    white_knights,
                                    white_bishops,
                                    white_rooks,
                                    white_queens,
                                    black_pawns,
                                    black_knights,
                                    black_bishops,
                                    black_rooks,
                                    black_queens,
                                )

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
        if display_promotion_modal and isinstance(promoting_piece, Pawn):
            promotion_modal_rects = draw_promote_modal(screen, promoting_piece)
        pg.display.flip()
    print("Goodbye!")
    pg.quit()


if __name__ == "__main__":
    main()
