import copy

from dumb_re.nfa import NFA, Alphabet, ReStack


def test_symbol():
    nfa = NFA.from_char(Alphabet.a)

    assert not ReStack(nfa, []).match()
    assert ReStack(nfa, [Alphabet.a]).match()
    assert not ReStack(nfa, [Alphabet.b]).match()
    assert not ReStack(nfa, [Alphabet.a, Alphabet.a]).match()

def test_concatenate():
    lhs = NFA.from_char(Alphabet.a)
    rhs = NFA.from_char(Alphabet.b)

    nfa = NFA.concatenate(lhs, rhs)

    assert not ReStack(nfa, []).match()
    assert not ReStack(nfa, [Alphabet.a]).match()
    assert not ReStack(nfa, [Alphabet.b]).match()
    assert ReStack(nfa, [Alphabet.a, Alphabet.b]).match()
    assert not ReStack(nfa, [Alphabet.b, Alphabet.a]).match()
    assert not ReStack(nfa, [Alphabet.a, Alphabet.a, Alphabet.b]).match()

def test_sum():
    lhs = NFA.from_char(Alphabet.a)
    rhs = NFA.from_char(Alphabet.b)

    nfa = NFA.sum(lhs, rhs)

    assert not ReStack(nfa, []).match()
    assert ReStack(nfa, [Alphabet.a]).match()
    assert ReStack(nfa, [Alphabet.b]).match()
    assert not ReStack(nfa, [Alphabet.a, Alphabet.a]).match()
    assert not ReStack(nfa, [Alphabet.a, Alphabet.a]).match()

def test_kleene_star_on_symb(symbol_nfa: NFA):
    nfa = NFA.kleene_star(symbol_nfa)

    assert ReStack(nfa, []).match()
    assert ReStack(nfa, [Alphabet.a]).match()
    assert ReStack(nfa, [Alphabet.a] * 10).match()
    assert not ReStack(nfa, [Alphabet.b]).match()

def test_kleene_star_on_sum():
    sum_nfa = NFA.sum(NFA.from_char(Alphabet.a), NFA.from_char(Alphabet.b))

    nfa = NFA.kleene_star(sum_nfa)

    assert ReStack(nfa, []).match()
    assert ReStack(nfa, [Alphabet.a]).match()
    assert ReStack(nfa, [Alphabet.b]).match()
    assert ReStack(nfa, [Alphabet.a, Alphabet.b] * 10).match()
    assert not ReStack(nfa, [Alphabet.c]).match()

