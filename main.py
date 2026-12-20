import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
data = open(os.path.join(inp, name), "rb").read()

total = 0
cache = {}
for tok in data.split():
    if tok[-1] in b"02468":
        sq = cache.get(tok)
        if sq is None:
            x = int(tok)
            sq = x * x
            cache[tok] = sq
        total += sq

with open(os.path.join(out, name[:-3] + ".out"), "w") as f:
    f.write(str(total) + "\n")
