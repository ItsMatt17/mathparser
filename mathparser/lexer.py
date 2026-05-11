from .token import Token, char_map, TokenType
from typing import List, Optional, Generator

class Lexer:
    def __init__(self, source : str):
        self.source : str = source
        self.tokens : List[Token] = []
        self.pos = -1 # TODO: Refactor so I don't have to start @ -1

    def scan_token(self) -> Token: 
        char: str = self.consume_char()

        if char == " ": 
            self.consume_whitespace()
            char = self.consume_char()

        if char in char_map: 
            return Token(char_map[char], self.pos)
        elif char.isdigit(): 
            start = self.pos
            val = [char]
            while self.peek_next().isdigit(): 
                char = self.consume_char()
                val.append(char)
            
            if self.peek_next() == ".":
                char = self.consume_char()
                val.append(char)
                while self.peek_next().isdigit(): 
                    char = self.consume_char()
                    val.append(char)
            return Token(TokenType.NUMBER, start, "".join(val))
        
        elif char.isalpha(): 
            start = self.pos
            chars = [char]
            while self.peek_next().isalpha(): 
                chars.append(self.consume_char())
            return Token(TokenType.STRING, self.pos, "".join(chars))
        
        else: 
            raise ValueError(f"Unable to parse character to token: {char}")

    def consume_char(self) -> str:
        self.pos += 1
        return self.source[self.pos] if not self.is_eof() else "\0"  
        
    def consume_whitespace(self) -> None: #There's problably still problems with this ngl where I am over consuming some chars 
        while self.peek_next() == " ": 
            self.consume_char()
    
    def peek_next(self, offset=1) -> str: 
        return self.source[self.pos + offset] if not self.is_eof(offset=offset) else "\0"  

    def peek(self) -> str: 
        return self.source[self.pos] if not self.is_eof() else "\0"  

    def scan(self) -> Generator[Token]:
        tok = self.scan_token()
        while(tok.type != TokenType.EOF):
            self.tokens.append(tok)    
            yield tok
            tok = self.scan_token()

    def scan_all(self) -> None: 
        for _ in self.scan(): 
            continue

    def is_eof(self, offset=0) -> bool:
        return self.pos + offset >= len(self.source)
    
    def __repr__(self) -> str:
        strs = []
        for tok in self.tokens: 
            strs.append(f"{tok.type}({v if (v := tok.val) else ""})")
        
        return f"[{", ".join(strs)}]"
    

if __name__ == "__main__": 
    l = Lexer("abc + 37 + 24 + 32.4332.0")
    
    l.scan_all()
    print(l)