"""Lossless S-expression reader and conservative structural CLIPS inspection.

This is documentation tooling, never an interpreter for expert decisions. Offsets
retain original whitespace, comments, strings and nested function expressions.
"""
from dataclasses import dataclass


@dataclass
class Expr:
    start: int
    end: int
    value: str | None = None
    children: list | None = None

    @property
    def head(self):
        return self.children[0].value if self.children else None

    def raw(self, source):
        return source[self.start:self.end]


def parse(source):
    """Read balanced expressions, including escaped strings and line comments."""
    i = 0
    def space():
        nonlocal i
        while i < len(source):
            if source[i].isspace():
                i += 1
            elif source[i] == ';':
                end = source.find('\n', i)
                i = len(source) if end < 0 else end + 1
            else:
                break
    def one():
        nonlocal i
        space()
        start = i
        if i >= len(source):
            raise ValueError('Unexpected end of CLIPS expression')
        if source[i] == '(':
            i += 1
            children = []
            while True:
                space()
                if i >= len(source):
                    raise ValueError(f'Unclosed expression at offset {start}')
                if source[i] == ')':
                    i += 1
                    return Expr(start, i, children=children)
                children.append(one())
        if source[i] == ')':
            raise ValueError(f'Unexpected closing parenthesis at offset {i}')
        if source[i] == '"':
            i += 1
            while i < len(source):
                if source[i] == '\\':
                    i += 2
                elif source[i] == '"':
                    i += 1
                    return Expr(start, i, value=source[start:i])
                else:
                    i += 1
            raise ValueError(f'Unclosed string at offset {start}')
        while i < len(source) and not source[i].isspace() and source[i] not in '();':
            i += 1
        return Expr(start, i, value=source[start:i])
    expressions = []
    space()
    while i < len(source):
        expressions.append(one())
        space()
    return expressions


def walk(expr):
    yield expr
    for child in expr.children or []:
        yield from walk(child)


def inspect_rule(expr, source, templates, declared_functions=()):
    children = expr.children
    divider = next(i for i, child in enumerate(children) if child.value == '=>')
    lhs, rhs = children[2:divider], children[divider+1:]
    declarations = [x for x in lhs if x.head == 'declare']
    salience = next((x.children[1].raw(source) for d in declarations for x in d.children if x.head == 'salience'), '0')
    conditions = [x for x in lhs if x.head != 'declare' and not (x.value or '').startswith('"')]
    reads, writes, unresolved, bindings = [], [], [], {}
    def condition(nodes, context=()):
        for i, node in enumerate(nodes):
            if not node.children:
                continue
            if node.head in {'and','or','not','logical','exists','forall'}:
                condition(node.children[1:], (*context, node.head))
            elif node.head == 'test':
                continue  # Function expressions are preserved, not fact patterns.
            elif node.head in templates:
                reads.append({'template':node.head, 'context':list(context), 'expression':node.raw(source)})
                if i >= 2 and nodes[i-1].value == '<-':
                    bindings[nodes[i-2].value] = node.head
            else:
                unresolved.append('Unresolved conditional element: '+node.raw(source))
    condition(conditions)
    for action in rhs:
        for node in walk(action):
            if node.head == 'assert':
                for fact in node.children[1:]:
                    if fact.head in templates:
                        writes.append({'operation':'assert','template':fact.head,'expression':fact.raw(source)})
                    else:
                        unresolved.append('Unresolved assertion: '+fact.raw(source))
            elif node.head in {'modify','retract','duplicate'}:
                targets = node.children[1:] if node.head == 'retract' else node.children[1:2]
                for target in targets:
                    template = bindings.get(target.value)
                    if template:
                        writes.append({'operation':node.head,'template':template,'expression':node.raw(source)})
                    else:
                        unresolved.append('Unresolved fact address: '+node.raw(source))
            elif node.head in {'assert-string','eval','build','load','reset','clear','funcall','do-for-all-facts','delayed-do-for-all-facts'}:
                unresolved.append('Dynamic/indirect side effects not interpreted: '+node.raw(source))
    # Preserve calls; unknown external functions may have unobservable side effects.
    known = {'assert','modify','retract','duplicate','bind','if','and','or','not','eq','neq','>','<','>=','<=','=','+','-','*','/','abs','fact-index','str-compare','create$','printout'}
    known.update(declared_functions)
    slot_heads = {x.head for action in rhs for x in walk(action) if x.head in templates}
    def functions(node):
        if node.head in {'assert','modify','duplicate'}:
            # Slot labels are data, while slot value lists are function calls.
            facts = node.children[1:] if node.head == 'assert' else [node]
            for fact in facts:
                slots = fact.children[1:] if node.head == 'assert' else node.children[2:]
                for slot in slots:
                    for val in (slot.children or [])[1:]:
                        if val.children:
                            yield from functions(val)
        else:
            if node.head:
                yield node.head
            for child in node.children or []:
                if child.children:
                    yield from functions(child)
    calls = sorted({f for action in rhs for f in functions(action)})
    for call in calls:
        if call not in known and call not in slot_heads:
            unresolved.append('Function side effects unresolved: '+call)
    return dict(salience=salience, conditions=[n.raw(source) for n in conditions],
                actions=[n.raw(source) for n in rhs], reads=reads, writes=writes,
                function_calls=calls, unresolved=sorted(set(unresolved)),
                source_expression=expr.raw(source))
