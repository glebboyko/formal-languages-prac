from __future__ import annotations

from dataclasses import dataclass

from .dumb_re import DumbRe, Alphabet


@dataclass
class _Config:
    re_expr: str
    target_symbol: Alphabet
    target_num: int

    @staticmethod
    def parse(str_config: str) -> _Config:
        split_config = list(filter(lambda x: x.strip(), str_config.split()))

        if len(split_config) < 3:
            raise ValueError(f"Not enough arguments provided: got {len(split_config)}; 3 are required")

        re_expr = ''.join(split_config[:-2])

        try:
            target_symbol = Alphabet[split_config[-2]]
            assert target_symbol != Alphabet.eps
        except (KeyError, AssertionError):
            raise ValueError(f"Argument 2: \'a\', \'b\' or \'c\' expected, got \'{split_config[-2]}\'")

        try:
            target_num = int(split_config[-1])
            assert target_num >= 0
        except (ValueError, AssertionError):
            raise ValueError(f"Argument 3: non negative integer expected, got string \'{split_config[-1]}\'")

        return _Config(
            re_expr=re_expr,
            target_symbol=target_symbol,
            target_num=target_num
        )


def intersects_lang(str_config: str) -> None:
    config = _Config.parse(str_config)

    pattern = DumbRe(config.re_expr)

    pattern.compiled.reset_to_eps([config.target_symbol])

    target_word = ''.join([config.target_symbol.name * config.target_num])

    answer = 'YES' if pattern.match(target_word) else 'NO'
    print(answer)
