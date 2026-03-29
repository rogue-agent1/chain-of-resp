from chain_of_resp import Pipeline, FunctionHandler, Middleware, Handler
p = Pipeline()
p.add(FunctionHandler(lambda r: r*2, lambda r: isinstance(r, int) and not isinstance(r, bool), "double"))
p.add(FunctionHandler(lambda r: r.upper(), lambda r: isinstance(r, str), "upper"))
assert p.process(5) == 10
assert p.process("hello") == "HELLO"
assert p.process([1,2]) is None
mw = Middleware()
log = []
mw.use(lambda ctx, nxt: (log.append("a"), nxt())[1])
mw.use(lambda ctx, nxt: (log.append("b"), nxt())[1])
mw.execute({})
assert log == ["a", "b"]
print("chain_of_resp tests passed")
