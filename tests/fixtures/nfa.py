from pytest import fixture

from dumb_re.nfa import Node, NFA, Alphabet


@fixture
def single_finished_nfa() -> NFA:
    return NFA(
        start_node=Node(
            adj_list=[],
            finish=True,
        )
    )


def _symbol_nfa(symbol: Alphabet) -> NFA:
    return NFA(
        start_node=Node(
            adj_list=[
                Node.Edge(
                    char=symbol,
                    target_node=Node(
                        adj_list=[],
                        finish=True
                    )
                )
            ],
            finish=False
        )
    )


@fixture
def symbol_nfa() -> NFA:
    return _symbol_nfa(Alphabet.a)


@fixture
def sum_nfa() -> NFA:
    return NFA(
        start_node=Node(
            adj_list=[
                Node.Edge(
                    char=Alphabet.eps,
                    target_node=Node(
                        adj_list=[
                            Node.Edge(
                                char=Alphabet.a,
                                target_node=Node(
                                    adj_list=[],
                                    finish=True
                                )
                            )
                        ],
                        finish=False
                    )
                ),
                Node.Edge(
                    char=Alphabet.eps,
                    target_node=Node(
                        adj_list=[
                            Node.Edge(
                                char=Alphabet.b,
                                target_node=Node(
                                    adj_list=[],
                                    finish=True
                                )
                            )
                        ],
                        finish=False
                    )
                )
            ],
            finish=False
        )
    )


@fixture
def kleene_nfa(symbol_nfa: NFA) -> NFA:
    symb = symbol_nfa.start_node
    base_node = Node(finish=True)

    symb.adj_list[0].target_node.finish = False
    symb.adj_list[0].target_node.adj_list.append(
        Node.Edge(
            char=Alphabet.eps,
            target_node=base_node
        )
    )

    base_node.adj_list.append(
        Node.Edge(
            char=Alphabet.eps,
            target_node=symb
        )
    )

    return NFA(
        start_node=base_node
    )


@fixture
def sum_kleene_nfa(kleene_nfa: NFA) -> NFA:
    lhs = kleene_nfa.start_node

    return NFA(
        start_node=Node(
            adj_list=[
                Node.Edge(
                    char=Alphabet.eps,
                    target_node=lhs
                ),
                Node.Edge(
                    char=Alphabet.eps,
                    target_node=Node(
                        adj_list=[
                            Node.Edge(
                                char=Alphabet.b,
                                target_node=Node(
                                    adj_list=[],
                                    finish=True
                                )
                            )
                        ],
                        finish=False
                    )
                )
            ],
            finish=False
        )
    )
