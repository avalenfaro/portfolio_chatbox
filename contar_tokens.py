from pathlib import Path
import tiktoken


def count_tokens_md(file_path: str | Path, encoding_name: str = "o200k_base") -> int:
    encoding = tiktoken.get_encoding(encoding_name)
    text = Path(file_path).read_text(encoding="utf-8")
    return len(encoding.encode(text))


total = 0
for md_file in Path("knowledge").rglob("*.md"):
    tokens = count_tokens_md(md_file)
    total += tokens
    print(f"{md_file}: {tokens} tokens")

print(f"Total: {total} tokens")