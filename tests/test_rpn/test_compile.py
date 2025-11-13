from dumb_re.rpn import RPN
from dumb_re.nfa import ReStack, Alphabet
import pytest

def test_empty():
    expr = ''

    with pytest.raises(ValueError, match='empty expression got'):
        RPN(expr).compile()

def test_no_operator():
    expr = 'ab'

    with pytest.raises(ValueError, match='operator missed: 2 parts remained unclaimed'):
        RPN(expr).compile()

def test_no_operand():
    expr = 'a+'

    with pytest.raises(ValueError, match="'\\+' on 2: two operands are necessary but only one is found"):
        RPN(expr).compile()

def test_only_operator():
    expr = '+'

    with pytest.raises(ValueError, match="'\\+' on 1: operands missed: 2 are necessary"):
        RPN(expr).compile()

def test_unknown_operator():
    expr = '~'

    with pytest.raises(ValueError, match="'\\~' on 1: unknown symbol found"):
        RPN(expr).compile()

def test_symbol():
    expr = 'a'

    nfa = RPN(expr).compile()

    assert not ReStack(nfa, []).match()
    assert ReStack(nfa, [Alphabet.a]).match()
    assert not ReStack(nfa, [Alphabet.b]).match()
    assert not ReStack(nfa, [Alphabet.a, Alphabet.a]).match()

def test_concatenation():
    expr = 'ab.'

    nfa = RPN(expr).compile()

    assert not ReStack(nfa, []).match()
    assert not ReStack(nfa, [Alphabet.a]).match()
    assert not ReStack(nfa, [Alphabet.b]).match()
    assert ReStack(nfa, [Alphabet.a, Alphabet.b]).match()
    assert not ReStack(nfa, [Alphabet.b, Alphabet.a]).match()
    assert not ReStack(nfa, [Alphabet.a, Alphabet.a, Alphabet.b]).match()


def test_sum():
    expr = 'ab+'

    nfa = RPN(expr).compile()

    assert not ReStack(nfa, []).match()
    assert ReStack(nfa, [Alphabet.a]).match()
    assert ReStack(nfa, [Alphabet.b]).match()
    assert not ReStack(nfa, [Alphabet.a, Alphabet.a]).match()
    assert not ReStack(nfa, [Alphabet.a, Alphabet.a]).match()

def test_kleene_star_on_symb():
    expr = 'a*'

    nfa = RPN(expr).compile()

    assert ReStack(nfa, []).match()
    assert ReStack(nfa, [Alphabet.a]).match()
    assert ReStack(nfa, [Alphabet.a] * 10).match()
    assert not ReStack(nfa, [Alphabet.b]).match()

def test_complex():
    expr = 'ab + c.aba. ∗ .bac. + . + ∗'

    nfa = RPN(expr).compile()

    assert ReStack(nfa, [
        Alphabet.a, Alphabet.c, Alphabet.a, Alphabet.b,
        Alphabet.a, Alphabet.b, Alphabet.a, Alphabet.b,
        Alphabet.b, Alphabet.c
    ]).match()
    assert not ReStack(nfa, [
        Alphabet.a, Alphabet.c, Alphabet.a, Alphabet.b,
        Alphabet.a, Alphabet.b, Alphabet.a, Alphabet.b,
        Alphabet.b, Alphabet.c, Alphabet.a, Alphabet.a
    ]).match()