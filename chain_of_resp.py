#!/usr/bin/env python3
"""Chain of Responsibility pattern. Zero dependencies."""

class Handler:
    def __init__(self, name=None):
        self._next = None; self.name = name or self.__class__.__name__

    def set_next(self, handler):
        self._next = handler; return handler

    def handle(self, request):
        if self._next: return self._next.handle(request)
        return None

class Pipeline:
    def __init__(self):
        self._handlers = []

    def add(self, handler):
        if self._handlers: self._handlers[-1].set_next(handler)
        self._handlers.append(handler)
        return self

    def process(self, request):
        if not self._handlers: return request
        return self._handlers[0].handle(request)

class FunctionHandler(Handler):
    def __init__(self, fn, predicate=None, name=None):
        super().__init__(name or fn.__name__)
        self._fn = fn; self._predicate = predicate

    def handle(self, request):
        if self._predicate is None or self._predicate(request):
            return self._fn(request)
        return super().handle(request)

class Middleware:
    def __init__(self):
        self._stack = []

    def use(self, fn):
        self._stack.append(fn); return self

    def execute(self, context):
        def run(idx):
            if idx >= len(self._stack): return context
            return self._stack[idx](context, lambda: run(idx + 1))
        return run(0)

if __name__ == "__main__":
    p = Pipeline()
    p.add(FunctionHandler(lambda r: r*2, lambda r: isinstance(r, int), "double"))
    p.add(FunctionHandler(lambda r: r.upper(), lambda r: isinstance(r, str), "upper"))
    print(p.process(5))
    print(p.process("hello"))
