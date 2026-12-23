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

PlayablePiece = Pawn | Knight | Bishop | Rook | Queen | King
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
