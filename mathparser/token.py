from dataclasses import dataclass
from enum import Enum, auto
from typing import Optional

class TokenType(Enum): 
    # -- Deliminators  --
    LPAREN = auto()
    RPAREN = auto()
    
    # -- Operators --
    MINUS = auto()
    PLUS = auto()
    SLASH = auto()
    STAR = auto()
    CARET = auto()
    PERIOD = auto()

    # -- Literals --
    NUMBER = auto()
    STRING = auto()

    # IDENTIFIER = auto()
    EOF = auto()

@dataclass(frozen=True, slots=True)
class Token: 
    type : TokenType 
    pos : int
    val : Optional[str] = None

char_map : dict[str, TokenType] = {

    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    "+": TokenType.PLUS,
    "-": TokenType.MINUS, 
    "*": TokenType.STAR, 
    "/": TokenType.SLASH, 
    ".": TokenType.PERIOD,
    "\0": TokenType.EOF 
}
