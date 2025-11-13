from unittest.mock import patch, MagicMock

import pytest

from dumb_re.intersects_lang import intersects_lang, _Config
from dumb_re.nfa import Alphabet


def test_parser_errors():
    not_enough_arguments = 'a b'
    wrong_target_char = 'a w 0'
    negative_length = 'a b -1'

    with pytest.raises(ValueError, match="Not enough arguments provided: got 2; 3 are required"):
        _Config.parse(not_enough_arguments)

    with pytest.raises(ValueError, match="Argument 2: 'a', 'b' or 'c' expected, got 'w'"):
        _Config.parse(wrong_target_char)

    with pytest.raises(ValueError, match="Argument 3: non negative integer expected, got string '-1'"):
        _Config.parse(negative_length)


def test_parser_correct():
    str_config = 'ab + c.aba. ∗ .bac. + . + ∗ a 2'

    config = _Config.parse(str_config)

    assert config.re_expr == 'ab+c.aba.∗.bac.+.+∗' \
           and config.target_symbol == Alphabet.a \
           and config.target_num == 2


@patch('builtins.print')
def test_intersect_true(mocked_print: MagicMock):
    true_config = 'ab + c.aba. ∗ .bac. + . + ∗ a 2'

    intersects_lang(true_config)
    mocked_print.assert_called_once_with('YES')


@patch('builtins.print')
def test_intersect_false(mocked_print: MagicMock):
    false_config = 'acb..bab.c. ∗ .ab.ba. + . + ∗a. a 0'

    intersects_lang(false_config)
    mocked_print.assert_called_once_with('NO')
