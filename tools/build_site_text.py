"""Takes the questions and answers from README.md, so that they are written only once."""
import re


def readme_faq(k):
    text = (k.ROOT / "README.md").read_text(encoding="utf-8")
    return re.findall(r"^\*\*(.+?\?)\*\* (.+)$", text.split("## ❓")[1].split("\n---")[0], re.M)
