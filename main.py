from mathparser import Lexer

if __name__ == "__main__": 
    l = Lexer("abc + 37 + 24 + 32.4332.0")
    
    l.scan_all()
    print(l)