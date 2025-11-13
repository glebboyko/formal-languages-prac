from dumb_re.dumb_re import DumbRe
import pytest


def test_wrong_word():
    re_expr = 'ab+'

    pattern = DumbRe(re_expr)
    with pytest.raises(ValueError, match="unknown symbol 'h' found on 1 position"):
        pattern.match('hello, world!')


def test_match():
    re_expr = 'ab + c.aba. ∗ .bac. + . + ∗'

    pattern = DumbRe(re_expr)
    assert pattern.match('acabababbc')
    assert not pattern.match('acabababbcaa')
