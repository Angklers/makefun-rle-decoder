import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
with open(os.path.join(inp, name), "rb") as f:
    data = f.read()[:-1]  # drop the single trailing LF

parts = []
i = 0
end = len(data)
while i < end:
    letter = data[i:i + 1]
    i += 1
    count = 0
    while i < end:
        digit = data[i]
        if digit > 57:  # next pair's letter
            break
        count = count * 10 + digit - 48
        i += 1
    parts.append(letter * count)

os.makedirs(out, exist_ok=True)
with open(os.path.join(out, name[:-3] + ".out"), "wb") as f:
    f.write(b"".join(parts) + b"\n")
