"""Read Classic Edition snapshots as inert content and adapt recorded Tutor states."""

import re
from dataclasses import dataclass, field
from html.parser import HTMLParser

from upstream import VOID


@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)
    line: int = 0

    def text(self):
        return "".join(c if isinstance(c, str) else c.text() for c in self.children)

    def nodes(self, tag=None):
        for node in self.children:
            if isinstance(node, Node):
                if tag is None or node.tag == tag:
                    yield node
                yield from node.nodes(tag)

    def has_class(self, name):
        return name in self.attrs.get("class", "").split()


class Document(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.root = Node("document")
        self.stack = [self.root]
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k: v or "" for k, v in attrs}, line=self.getpos()[0])
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def legacy_value(value):
    if not isinstance(value, list):
        return value
    if len(value) == 2 and value[0] == "REF":
        return {"ref": str(value[1])}
    if len(value) == 2 and value[0] == "SPECIAL_FLOAT":
        return {"type": "repr", "value": str(value[1])}
    raise ValueError(f"Unknown encoded Tutor value: {str(value)[:80]}")


def legacy_heap(obj):
    kind, *items = obj
    if kind in ("LIST", "TUPLE"):
        return {"type": kind.lower(), "items": [legacy_value(x) for x in items]}
    if kind == "DICT":
        return {"type": "dict", "entries": [[legacy_value(k), legacy_value(v)] for k, v in items]}
    if kind == "FUNCTION":
        name, _, args = items[0].partition("(")
        return {"type": "function", "name": name, "params": args.removesuffix(")"),
                "parentId": items[1], "builtin": False}
    raise ValueError(f"Unknown Tutor heap kind {kind}")


def legacy_trace(raw):
    steps = []
    previous = None
    for item in raw["trace"]:
        globals_ = item.get("globals", {})
        stack = item.get("stack_to_render", [])
        frames = [{"id": 0, "name": "<module>", "parentId": None, "active": True,
                   "highlighted": not stack, "locals": [
                       [k, legacy_value(globals_[k])] for k in item.get("ordered_globals", globals_)
                       if k in globals_]}]
        for original in stack:
            locals_ = original["encoded_locals"]
            parents = original.get("parent_frame_id_list", [])
            frame = {"id": original["frame_id"], "name": original["func_name"],
                     "parentId": parents[0] if parents else None,
                     "active": not original.get("is_zombie", False),
                     "highlighted": original.get("is_highlighted", False),
                     "locals": [[k, legacy_value(locals_[k])] for k in original["ordered_varnames"]
                                if k != "__return__" and k in locals_]}
            if "__return__" in locals_:
                frame["returnVal"] = legacy_value(locals_["__return__"])
            frames.append(frame)
        event = item["event"]
        line = item.get("line", previous or 1)
        step = {"line": line, "prevLine": previous, "frames": frames,
                "event": "exception" if "exception" in event else "return" if event == "return" else "line",
                "heap": {k: legacy_heap(v) for k, v in item.get("heap", {}).items()}}
        if "exception_msg" in item:
            kind, _, msg = item["exception_msg"].partition(": ")
            step["exception"] = {"type": kind, "message": msg}
        if item.get("stdout"):
            step["stdout"] = item["stdout"]
        steps.append(step)
        previous = line
    return {"code": raw["code"], "steps": steps}


def section_number(title):
    match = re.match(r"^(\d+\.\d+(?:\.\d+)?)\s", title.strip())
    return match[1] if match else None
