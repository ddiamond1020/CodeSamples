"""
File: tokens.py
Tokens for processing expressions.

Co-Authors: Kenneth A. Lambert
            Alex McRandal
            Danyelle Diamond
            Noah Peek
"""

class Token(object):

    UNKNOWN  = 0        # unknown
    
    INT      = 4        # integer
            
    MINUS    = 5        # minus    operator
    PLUS     = 6        # plus     operator
    MUL      = 7        # multiply operator
    DIV      = 8        # divide   operator
    
    LEFT     = 3        # left parenthesis
    RIGHT    = -1       # right parenthesis

    FIRST_OP = 5        # first operator code

    #---------Precedence Integers----------

    NO_PRECEDENCE      = 0     #integer
    LOWEST_PRECEDENCE  = 1     #plus/minus      operators
    HIGHEST_PRECEDENCE = 2     #multiply/divide operators

    FIRST_PRECEDENCE   = 0     #first precedence integer

    #End Precedence Integers
    

    def __init__(self, value):
        if type(value) == int:
            self._type = Token.INT
            self._precedence = Token.NO_PRECEDENCE          #Integers have no precedence
        else:
            self._type = self._makeType(value)
            self._precedence = self._makePrecedence(value)  #Assign the precedence
        self._value = value

    def isOperator(self):
        return self._type >= Token.FIRST_OP

    def __str__(self):
        return '<' + str(self._value) + ', ' + str(self._precedence) + '>'
    
    def getType(self):
       return self._type
    
    def getValue(self):
       return self._value

    def getPrecedence(self):
        """Get the precedence of a Token.
            Returns: An integer (the greater the int, the higher the precedence)"""
        return self._precedence

    def _makeType(self, ch):
        if   ch == '*': return Token.MUL
        elif ch == '/': return Token.DIV
        elif ch == '+': return Token.PLUS
        elif ch == '-': return Token.MINUS
        elif ch == '(': return Token.LEFT
        elif ch == ')': return Token.RIGHT
        else:           return Token.UNKNOWN;

    def _makePrecedence(self, ch):
        """ Give the precedence of an operator.
            Returns: An integer that represencts the precedence of the given operator"""
        if ch == '+' or ch == '-':
            return Token.LOWEST_PRECEDENCE
        elif ch == '*' or ch == '/':
            return Token.HIGHEST_PRECEDENCE
        else:
            return Token.NO_PRECEDENCE

def main():
    # A simple tester program
    plus = Token("+")
    minus = Token("-")
    mul = Token("*")
    div = Token("/")
    unknown = Token("#")
    anInt = Token(34)
    print(plus, minus, mul, div, unknown, anInt)

if __name__ == '__main__': 
    main()

