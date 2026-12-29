with open("generate_memo.py", "r") as f:
    code = f.read()

# Replace memo_content = """ with memo_content = r"""
code = code.replace('memo_content = """', 'memo_content = r"""', 1)

with open("generate_memo.py", "w") as f:
    f.write(code)

print("Updated generate_memo.py to use raw string.")
