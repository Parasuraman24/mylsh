"""Build docs/mylsh_documentation.docx from the sources. Needs python-docx."""

import ast
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / "mylsh"))
from _man import ROOT, _definitions, dotted, parse  # noqa: E402


def first(node) -> str:
    text = (ast.get_docstring(node) or "").strip().split("\n\n")[0]
    return " ".join(text.replace("**", "").replace("``", "").split()) or "No description in the source."


def clean(text: str) -> str:
    return "".join(c for c in text if c.isprintable())


def add_item(doc, label: str, text: str, style: str = "List Bullet") -> None:
    p = doc.add_paragraph(style=style)
    p.add_run(label).bold = True
    p.add_run(" - " + clean(text))


doc = Document()
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(10)
doc.add_heading("mylsh 0.1.0 Documentation", 0)
doc.add_paragraph(
    "Author: PARASURAMAN E (g63909731@gmail.com)\n"
    "https://github.com/Parasuraman24/mylsh\n"
    "Derived from langchain-community 0.4.2, MIT License, Copyright (c) LangChain."
)
for title, body in (
    ("Installation", "pip install mylsh\nPython 3.10 or newer. Most integrations "
     "also need their own third-party library."),
    ("Quick start", "from mylsh.document_loaders import TextLoader\n"
     "docs = TextLoader('notes.txt').load()"),
    ("The manual: mylsh.man()", "mylsh.man() opens a file-manager style window. "
     "Use mylsh.man('llms') to start in a sub-package.\nClick an icon for help, "
     "double-click to open it. Use Search to find a class or function.\n"
     "On Debian or Kali install tkinter with: sudo apt install python3-tk"),
    ("Migrating", "Replace langchain_community with mylsh in imports. Code inside "
     "langchain-classic that loads langchain_community still needs that package."),
):
    doc.add_heading(title, 1)
    doc.add_paragraph(body)

files = [
    p for p in sorted(ROOT.rglob("*.py"))
    if not any(x.startswith("_") and x != "__init__.py" for x in p.relative_to(ROOT).parts)
]
doc.add_heading("Sub-packages", 1)
for p in sorted(ROOT.iterdir()):
    if p.is_dir() and (p / "__init__.py").exists() and not p.name.startswith("_"):
        add_item(doc, "mylsh." + p.name, first(parse(p / "__init__.py")))

doc.add_heading("API reference", 1)
counts = {"modules": 0, "classes": 0, "functions": 0}
for path in files:
    tree = parse(path)
    nodes = _definitions(tree.body)
    if not nodes:
        continue
    counts["modules"] += 1
    name = dotted(path).removesuffix(".__init__")
    doc.add_heading(name, 2)
    for node in nodes:
        is_class = isinstance(node, ast.ClassDef)
        counts["classes" if is_class else "functions"] += 1
        add_item(doc, f"class {node.name}" if is_class else f"{node.name}()", first(node))
        methods = {m.name: m for m in reversed(_definitions(node.body))} if is_class else {}
        for method in reversed(methods.values()):
            add_item(doc, f"{method.name}()", first(method), "List Bullet 2")

doc.save(BASE / "docs" / "mylsh_documentation.docx")
print(counts)
