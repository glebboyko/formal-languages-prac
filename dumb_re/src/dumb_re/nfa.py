from __future__ import annotations

from collections import deque
from copy import deepcopy
from dataclasses import dataclass, field
from enum import Enum, auto
from itertools import chain


class Alphabet(Enum):
    a = auto()
    b = auto()
    c = auto()
    eps = auto()

    @staticmethod
    def from_raw(char: str) -> Alphabet | None:
        if char == '1':
            return Alphabet.eps

        try:
            return Alphabet[char]
        except KeyError:
            return None


@dataclass(repr=False, eq=False)
class Node:
    @dataclass(repr=False, eq=False)
    class Edge:
        char: Alphabet
        target_node: Node

    adj_list: list[Edge] = field(default_factory=list)
    finish: bool = False


@dataclass
class NFA:
    start_node: Node

    def _get_finish_nodes(self) -> list[Node]:
        finish_nodes = []

        visited = {id(self.start_node)}
        queue = deque([self.start_node])
        if self.start_node.finish:
            finish_nodes.append(self.start_node)

        while queue:
            node = queue[0]
            for edge in node.adj_list:
                if id(edge.target_node) in visited:
                    continue

                visited.add(id(edge.target_node))
                queue.append(edge.target_node)
                if edge.target_node.finish:
                    finish_nodes.append(edge.target_node)

            queue.popleft()

        return finish_nodes

    def reset_to_eps(self, to_save: list[Alphabet]):
        visited = {id(self.start_node)}
        queue = deque([self.start_node])

        while queue:
            node = queue[0]
            for edge in node.adj_list:
                if edge.char not in to_save:
                    edge.char = Alphabet.eps

                if id(edge.target_node) in visited:
                    continue

                visited.add(id(edge.target_node))
                queue.append(edge.target_node)

            queue.popleft()

    @staticmethod
    def from_char(char: Alphabet) -> NFA:
        node = Node(
            adj_list=[
                Node.Edge(
                    char=char,
                    target_node=Node(
                        finish=True
                    )
                )
            ]
        )

        return NFA(node)

    @staticmethod
    def concatenate(lhs: NFA, rhs: NFA) -> NFA:
        lhs = deepcopy(lhs)
        rhs = deepcopy(rhs)

        for lhs_finish_node in lhs._get_finish_nodes():
            lhs_finish_node.finish = False
            lhs_finish_node.adj_list.append(Node.Edge(Alphabet.eps, rhs.start_node))

        return lhs

    @staticmethod
    def sum(lhs: NFA, rhs: NFA) -> NFA:
        lhs = deepcopy(lhs)
        rhs = deepcopy(rhs)

        finish_node = Node(finish=True)

        for curr_finish_node in chain(lhs._get_finish_nodes(), rhs._get_finish_nodes()):
            curr_finish_node.finish = False
            curr_finish_node.adj_list.append(Node.Edge(Alphabet.eps, finish_node))

        start_node = Node(
            adj_list=[
                Node.Edge(
                    char=Alphabet.eps,
                    target_node=lhs.start_node
                ),
                Node.Edge(
                    char=Alphabet.eps,
                    target_node=rhs.start_node
                )
            ],
            finish=False
        )

        return NFA(start_node)

    @staticmethod
    def kleene_star(nfa: NFA) -> NFA:
        nfa = deepcopy(nfa)

        border_node = Node(
            adj_list=[
                Node.Edge(
                    char=Alphabet.eps,
                    target_node=nfa.start_node
                )
            ],
            finish=True
        )

        for finish_node in nfa._get_finish_nodes():
            finish_node.finish = False
            finish_node.adj_list.append(
                Node.Edge(
                    char=Alphabet.eps,
                    target_node=border_node
                )
            )

        return NFA(border_node)


class ReStack:
    @dataclass
    class Record:
        node: Node
        index: int = 0
        read_offset: int = 0

    def __init__(self, nfa: NFA, word: list[Alphabet]):
        self.stack = deque((ReStack.Record(nfa.start_node),))
        self.occurrences: dict[int, list[int]] = {
            id(self.stack[0].node): [0]
        }

        self.word = word

    def match(self) -> bool:
        while self.stack:
            curr_node = self.stack[-1]

            if curr_node.read_offset == len(self.word) and curr_node.node.finish:
                return True
            elif curr_node.index == len(curr_node.node.adj_list) \
                    or self._creates_eps_loop(curr_node.node.adj_list[curr_node.index]):
                self._pop()
            elif curr_node.node.adj_list[curr_node.index].char == Alphabet.eps:
                self._push(self.Record(
                    node=curr_node.node.adj_list[curr_node.index].target_node,
                    read_offset=curr_node.read_offset
                ))
            elif curr_node.read_offset < len(self.word) \
                    and curr_node.node.adj_list[curr_node.index].char == self.word[curr_node.read_offset]:
                self._push(self.Record(
                    node=curr_node.node.adj_list[curr_node.index].target_node,
                    read_offset=curr_node.read_offset + 1
                ))
            else:
                self.stack[-1].index += 1

        return False

    def _creates_eps_loop(self, edge: Node.Edge) -> bool:
        if edge.char != Alphabet.eps:
            return False

        try:
            last_index = self.occurrences[id(edge.target_node)][-1]
        except (KeyError, IndexError):
            return False

        return self.stack[last_index].read_offset == self.stack[-1].read_offset

    def _pop(self):
        try:
            curr_node = self.stack[-1].node
            self.occurrences[id(curr_node)].pop()

            self.stack.pop()
            self.stack[-1].index += 1
        except IndexError:
            return

    def _push(self, record: Record):
        self.occurrences.setdefault(id(record.node), []).append(len(self.stack))
        self.stack.append(record)
