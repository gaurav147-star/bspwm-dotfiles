#!/usr/bin/env python3
"""Rofi calculator. Enter evaluates; Enter on an empty line copies the result."""
import ast, math, operator, subprocess

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv,
       ast.Mod: operator.mod, ast.Pow: operator.pow,
       ast.USub: operator.neg, ast.UAdd: operator.pos}
NAMES = {k: getattr(math, k) for k in
         "pi e sqrt sin cos tan asin acos atan log log2 log10 exp floor ceil radians degrees".split()}
NAMES.update(abs=abs, round=round)

def ev(n, ans):
    if isinstance(n, ast.Constant) and type(n.value) in (int, float):
        return n.value
    if isinstance(n, ast.Name):
        return ans if n.id == "ans" else NAMES[n.id]
    if isinstance(n, ast.UnaryOp):
        return OPS[type(n.op)](ev(n.operand, ans))
    if isinstance(n, ast.BinOp):
        a, b = ev(n.left, ans), ev(n.right, ans)
        if isinstance(n.op, ast.Pow) and abs(b) > 1000:
            raise ValueError("exponent too large")
        return OPS[type(n.op)](a, b)
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and not n.keywords:
        return NAMES[n.func.id](*[ev(a, ans) for a in n.args])
    raise ValueError("unsupported")

def calc(text, ans=0):
    r = ev(ast.parse(text.replace("^", "**"), mode="eval").body, ans)
    return f"{r:.12g}" if isinstance(r, float) else str(r)

def main():
    result, msg = None, "Type a sum, e.g. 12*(3+4), sqrt(2), ans/2"
    while True:
        p = subprocess.run(["rofi", "-dmenu", "-p", "Calc", "-mesg", msg, "-l", "0"],
                           input="", capture_output=True, text=True)
        if p.returncode != 0:
            return
        text = p.stdout.strip()
        if not text:
            if result is not None:
                subprocess.run(["xclip", "-selection", "clipboard"], input=result, text=True)
            return
        try:
            result = calc(text, float(result or 0))
            msg = f"{text} = {result}   (Enter copies)"
        except Exception:
            msg = "Could not calculate that"
        msg = msg.replace("&", "&amp;").replace("<", "&lt;")

if __name__ == "__main__":
    main()
