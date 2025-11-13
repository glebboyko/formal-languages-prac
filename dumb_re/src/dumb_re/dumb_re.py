from .nfa import ReStack, Alphabet
from .rpn import RPN


class DumbRe:
    def __init__(self, re_expr: str):
        self.compiled = RPN(re_expr).compile()

    def match(self, word: str) -> bool:
        tokens = []
        for index, raw_symbol in enumerate([symbol for symbol in word]):
            try:
                tokens.append(Alphabet[raw_symbol])
            except KeyError:
                raise ValueError(f"unknown symbol \'{raw_symbol}\' found on {index + 1} position")

        return ReStack(self.compiled, tokens).match()
