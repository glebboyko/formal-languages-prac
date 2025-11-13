from dumb_re.nfa import NFA, Alphabet


def test_finish_nodes_single(single_finished_nfa: NFA):
    finish_node = single_finished_nfa._get_finish_nodes()

    assert len(finish_node) == 1
    assert id(single_finished_nfa.start_node) == id(finish_node[0])


def test_finish_nodes_sum(sum_nfa: NFA):
    finish_nodes = sum_nfa._get_finish_nodes()

    assert len(finish_nodes) == 2

    ids = list(map(lambda x: id(x), finish_nodes))

    assert id(sum_nfa.start_node.adj_list[0].target_node.adj_list[0].target_node) in ids
    assert id(sum_nfa.start_node.adj_list[1].target_node.adj_list[0].target_node) in ids


def test_finish_nodes_complex(sum_kleene_nfa: NFA):
    finish_nodes = sum_kleene_nfa._get_finish_nodes()

    assert len(finish_nodes) == 2

    ids = list(map(lambda x: id(x), finish_nodes))

    assert id(sum_kleene_nfa.start_node.adj_list[0].target_node) in ids
    assert id(sum_kleene_nfa.start_node.adj_list[1].target_node.adj_list[0].target_node) in ids


def test_reset_to_eps_sum(sum_nfa: NFA):
    sum_nfa.reset_to_eps([Alphabet.a])

    assert sum_nfa.start_node.adj_list[0].char == Alphabet.eps and sum_nfa.start_node.adj_list[1].char == Alphabet.eps

    assert sum_nfa.start_node.adj_list[0].target_node.adj_list[0].char == Alphabet.a
    assert sum_nfa.start_node.adj_list[1].target_node.adj_list[0].char == Alphabet.eps

def test_reset_to_eps_complex(sum_kleene_nfa: NFA):
    sum_kleene_nfa.reset_to_eps([Alphabet.b])

    assert sum_kleene_nfa.start_node.adj_list[0].char == Alphabet.eps and sum_kleene_nfa.start_node.adj_list[1].char == Alphabet.eps

    assert sum_kleene_nfa.start_node.adj_list[0].target_node.adj_list[0].char == Alphabet.eps \
           and sum_kleene_nfa.start_node.adj_list[0].target_node.adj_list[0].target_node.adj_list[0].char == Alphabet.eps
    assert sum_kleene_nfa.start_node.adj_list[1].target_node.adj_list[0].char == Alphabet.b