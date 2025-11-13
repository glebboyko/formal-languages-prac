from collections import deque

from . import nfa


class RPN:
    def __init__(self, re_expr: str):
        tokens = list(filter(lambda x: x.strip(), [char for char in re_expr]))
        self.re_expr = ''.join(tokens)
        self.stack_src: deque[str] = deque(tokens)
        self.stack_dst: deque[nfa.NFA] = deque()

    def compile(self) -> nfa.NFA:
        while self.stack_src:
            symbol = self.stack_src[0]
            char = nfa.Alphabet.from_raw(symbol)
            self.stack_src.popleft()

            if char is not None:
                curr_nfa = nfa.NFA.from_char(char)
                self.stack_dst.append(curr_nfa)
                continue

            if symbol not in ('.', '+', '∗', '*'):
                raise ValueError(f"\'{symbol}\' on {self._current_index}: unknown symbol found")

            required_operands = 1 if symbol in ('∗', '*') else 2
            if len(self.stack_dst) < required_operands:
                if len(self.stack_dst) == 0:
                    raise ValueError(
                        f"\'{symbol}\' on {self._current_index}: operands missed: {required_operands} are necessary")
                if len(self.stack_dst) == 1:
                    raise ValueError(
                        f"\'{symbol}\' on {self._current_index}: two operands are necessary but only one is found")

            match symbol:
                case '.':
                    new_nfa = nfa.NFA.concatenate(*self._pop_dst(2))
                case '+':
                    new_nfa = nfa.NFA.sum(*self._pop_dst(2))
                case '∗' | '*':
                    new_nfa = nfa.NFA.kleene_star(*self._pop_dst(1))

            self.stack_dst.append(new_nfa)

        if len(self.stack_dst) == 0:
            raise ValueError("empty expression got")
        if len(self.stack_dst) > 1:
            unclaimed = self._current_index
            raise ValueError(f"operator missed: {unclaimed} parts remained unclaimed")

        return self.stack_dst[0]

    @property
    def _current_index(self) -> int:
        return len(self.re_expr) - len(self.stack_src)

    def _pop_dst(self, num: int) -> list[nfa.NFA]:
        array = []
        for i in range(num):
            array.insert(0, self.stack_dst[-1])
            self.stack_dst.pop()

        return array
