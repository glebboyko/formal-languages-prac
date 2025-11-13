from dumb_re.nfa import Alphabet, ReStack


def test_empty_nfa(single_finished_nfa):
    assert ReStack(single_finished_nfa, []).match()
    assert not ReStack(single_finished_nfa, [Alphabet.a]).match()


def test_symbol(symbol_nfa):
    assert not ReStack(symbol_nfa, []).match()
    assert ReStack(symbol_nfa, [Alphabet.a]).match()
    assert not ReStack(symbol_nfa, [Alphabet.b]).match()
    assert not ReStack(symbol_nfa, [Alphabet.a, Alphabet.a]).match()


def test_sum(sum_nfa):
    assert not ReStack(sum_nfa, []).match()
    assert ReStack(sum_nfa, [Alphabet.a]).match()
    assert ReStack(sum_nfa, [Alphabet.b]).match()
    assert not ReStack(sum_nfa, [Alphabet.c]).match()
    assert not ReStack(sum_nfa, [Alphabet.a, Alphabet.a]).match()
    assert not ReStack(sum_nfa, [Alphabet.a, Alphabet.b]).match()


def test_keene_star(kleene_nfa):
    assert ReStack(kleene_nfa, []).match()
    assert ReStack(kleene_nfa, [Alphabet.a]).match()
    assert not ReStack(kleene_nfa, [Alphabet.b]).match()
    assert ReStack(kleene_nfa, [Alphabet.a] * 10).match()


def test_complex(sum_kleene_nfa):
    assert ReStack(sum_kleene_nfa, []).match()
    assert ReStack(sum_kleene_nfa, [Alphabet.a]).match()
    assert ReStack(sum_kleene_nfa, [Alphabet.b]).match()
    assert ReStack(sum_kleene_nfa, [Alphabet.a] * 10).match()
    assert not ReStack(sum_kleene_nfa, [Alphabet.a, Alphabet.b]).match()
    assert not ReStack(sum_kleene_nfa, [Alphabet.b, Alphabet.a]).match()
    assert not ReStack(sum_kleene_nfa, [Alphabet.c]).match()
