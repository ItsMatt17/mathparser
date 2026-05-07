from typing import List, Optional, Any
from enum import Enum, auto
from dataclasses import dataclass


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

    # -- Literals --
    NUMBER = auto()
    STRING = auto()


    IDENTIFIER = auto()
    EOF = auto()

@dataclass(frozen=True)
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
    "\0": TokenType.EOF 

}

class Lexer:
    def __init__(self, source : str):
        self.source = source
        self.tokens = []
        self.pos = -1

    def scan_token(self): 
        char = self.consume_char()

        if char == " ": 
            self.consume_whitespace()
            char = self.consume_char()

        if char in char_map: return Token(char_map[char], self.pos)
        elif char.isdigit(): 
            start = self.pos
            val = [char]
            while (char := self.consume_char()).isdigit(): 
                val.append(char)

            return Token(TokenType.NUMBER, start, "".join(val))


    def consume_char(self) -> str:
        self.pos += 1
        if self.is_eof(): v = "\0"
        else: v = self.source[self.pos]        
        return v
        
    def consume_whitespace(self) -> None: 
        while self.consume_char() == " " and self.peek() == " ": 
            continue
    
    def peek(self) -> str: 
        if self.pos + 1 >= len(self.source): # TODO: refactor this to include into eof method 
            return "\0"
        return self.source[self.pos + 1]

    def scan(self):
        while(not self.is_eof()): 
            self.tokens.append(self.scan_token())            

    def is_eof(self) -> bool:
        return self.pos >= len(self.source)
        

if __name__ == "__main__": 
    l = Lexer("(31232 + 2")
    l.scan()
    print(l.tokens)