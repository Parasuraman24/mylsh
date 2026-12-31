"""Graphical manual for mylsh, styled like the Kali Linux file manager.

Sources are read with ``ast`` and never imported, so help works even when
the optional third-party dependencies of a module are not installed.
"""

from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent

BG, SIDE, BAR, FG, DIM = "#23252e", "#1b1d24", "#2d303b", "#e6e6e6", "#8b90a0"
BLUE, SEL, GREEN = "#367bf0", "#34496e", "#5ee2a0"


def _signature(node: ast.AST) -> str:
    if isinstance(node, ast.ClassDef):
        bases = ", ".join(ast.unparse(b) for b in node.bases)
        return f"class {node.name}({bases})" if bases else f"class {node.name}"
    prefix = "async def" if isinstance(node, ast.AsyncFunctionDef) else "def"
    returns = f" -> {ast.unparse(node.returns)}" if node.returns else ""
    return f"{prefix} {node.name}({ast.unparse(node.args)}){returns}"


def _definitions(body: list) -> list:
    kinds = (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
    return [n for n in body if isinstance(n, kinds) and not n.name.startswith("_")]


def parse(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"))


def locate(topic: str) -> Path | None:
    """Map a topic such as ``"mylsh.llms.openai"`` to a folder or file."""
    parts = [p for p in topic.split(".") if p]
    if parts[:1] == ["mylsh"]:
        parts = parts[1:]
    target = ROOT.joinpath(*parts)
    if not target.is_dir():
        target = target.with_suffix(".py")
    return target if target.exists() else None


def entries(path: Path) -> list:
    """Children of a location as ``(kind, name, target)`` tuples."""
    if path.is_dir():
        dirs, files = [], []
        for p in sorted(path.iterdir()):
            if p.name.startswith("_"):
                continue
            if p.is_dir() and any(p.rglob("*.py")):
                dirs.append(("folder", p.name, p))
            elif p.suffix == ".py":
                files.append(("module", p.name, p))
        return dirs + files
    return [
        ("class" if isinstance(n, ast.ClassDef) else "function", n.name, (path, n))
        for n in _definitions(parse(path).body)
    ]


def dotted(path: Path) -> str:
    parts = ["mylsh", *path.relative_to(ROOT).with_suffix("").parts]
    return ".".join(parts)


def describe(target) -> str:
    """Help text for a folder, a module file or a ``(file, node)`` pair."""
    if isinstance(target, tuple):
        path, node = target
        lines = [
            f"from {dotted(path)} import {node.name}",
            "",
            _signature(node),
            "",
            ast.get_docstring(node) or "No description in the source.",
        ]
        if isinstance(node, ast.ClassDef):
            methods = _definitions(node.body)
            if methods:
                lines += ["", "METHODS"]
            for m in methods:
                doc = (ast.get_docstring(m) or "").strip().split("\n")[0]
                lines += ["", "  " + _signature(m), "      " + doc]
        return "\n".join(lines)

    source = target / "__init__.py" if target.is_dir() else target
    doc = ast.get_docstring(parse(source)) if source.exists() else None
    name = "mylsh" if target == ROOT else dotted(target)
    names = [n for _, n, _ in entries(target)]
    return "\n".join(
        [
            name,
            "",
            doc or "No description in the source.",
            "",
            f"CONTENTS ({len(names)})",
            *("  " + n for n in names),
        ]
    )


def search(term: str, limit: int = 300) -> list:
    """Find sub-packages, modules, classes and functions by name."""
    term, found = term.lower(), []
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT)
        if any(part.startswith("_") and part != "__init__.py" for part in rel.parts):
            continue
        if path.is_dir():
            if term in path.name.lower():
                found.append(("folder", dotted(path), path))
        elif path.suffix == ".py":
            if path.name != "__init__.py" and term in path.stem.lower():
                found.append(("module", dotted(path), path))
            for kind, name, target in entries(path):
                if term in name.lower():
                    found.append((kind, f"{name}  ({dotted(path)})", target))
        if len(found) >= limit:
            break
    return found[:limit]


class ManualWindow:
    CELL_W, CELL_H = 132, 100

    def __init__(self, root, topic: str = "") -> None:
        import tkinter as tk
        from tkinter import ttk

        self.tk, self.root = tk, root
        self.path, self.history, self.items, self.selected = ROOT, [], [], None
        root.title("mylsh manual - File Manager")
        root.geometry("1150x740")
        root.minsize(760, 480)
        root.configure(bg=BG)

        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure(
            "Vertical.TScrollbar", background=BAR, troughcolor=SIDE,
            bordercolor=SIDE, arrowcolor=FG,
        )

        bar = tk.Frame(root, bg=BAR, padx=6, pady=6)
        bar.pack(fill="x")
        for text, command in (
            ("\u2190", self.back), ("\u2191", self.up), ("\u2302", self.home)
        ):
            tk.Button(
                bar, text=text, command=command, width=3, bg=BAR, fg=FG,
                activebackground=SEL, activeforeground=FG, bd=0,
            ).pack(side="left", padx=1)
        self.location = tk.Label(
            bar, bg=SIDE, fg=FG, anchor="w", padx=10, font=("TkFixedFont", 10)
        )
        self.location.pack(side="left", fill="x", expand=True, padx=8, ipady=4)
        self.query = tk.Entry(
            bar, bg=SIDE, fg=FG, insertbackground=FG, bd=0, width=24
        )
        self.query.pack(side="right", ipady=5)
        tk.Label(bar, text="Search:", bg=BAR, fg=DIM).pack(side="right", padx=4)
        self.query.bind("<Return>", lambda e: self.run_search())

        self.status = tk.Label(root, bg=BAR, fg=DIM, anchor="w", padx=10)
        self.status.pack(side="bottom", fill="x")

        main = tk.PanedWindow(root, bg=BAR, sashwidth=4, bd=0)
        main.pack(fill="both", expand=True)

        side = tk.Frame(main, bg=SIDE)
        main.add(side, width=210)
        tk.Label(side, text="Places", bg=SIDE, fg=DIM, anchor="w").pack(
            fill="x", padx=10, pady=(8, 2)
        )
        self.places = tk.Listbox(
            side, bg=SIDE, fg=FG, bd=0, highlightthickness=0,
            selectbackground=BLUE, selectforeground="white",
            activestyle="none", exportselection=False,
        )
        self.places.pack(fill="both", expand=True, padx=4)
        self.folders = [ROOT] + [t for k, _, t in entries(ROOT) if k == "folder"]
        for folder in self.folders:
            icon = "\u2302  " if folder == ROOT else "\u25a0  "
            self.places.insert("end", icon + folder.name)
        self.places.bind("<<ListboxSelect>>", self.on_place)

        right = tk.PanedWindow(main, orient="vertical", bg=BAR, sashwidth=4, bd=0)
        main.add(right)

        files = tk.Frame(right, bg=BG)
        right.add(files, height=360)
        self.canvas = tk.Canvas(files, bg=BG, highlightthickness=0)
        scroll = ttk.Scrollbar(files, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.draw())
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Double-Button-1>", self.on_open)
        for widget, delta in (("<Button-4>", -2), ("<Button-5>", 2)):
            self.canvas.bind(widget, lambda e, d=delta: self.canvas.yview_scroll(d, "units"))
        self.canvas.bind(
            "<MouseWheel>",
            lambda e: self.canvas.yview_scroll(-2 if e.delta > 0 else 2, "units"),
        )

        helpbox = tk.Frame(right, bg=SIDE)
        right.add(helpbox)
        self.text = tk.Text(
            helpbox, bg=SIDE, fg=FG, bd=0, padx=12, pady=8, wrap="word",
            font=("TkFixedFont", 10), highlightthickness=0,
        )
        scroll2 = ttk.Scrollbar(helpbox, command=self.text.yview)
        self.text.configure(yscrollcommand=scroll2.set)
        scroll2.pack(side="right", fill="y")
        self.text.pack(side="left", fill="both", expand=True)
        self.text.tag_configure("title", foreground=GREEN)

        root.bind("<Alt-Left>", lambda e: self.back())
        root.bind("<Alt-Up>", lambda e: self.up())

        start = locate(topic)
        self.navigate(start or ROOT, remember=False)
        if topic and start is None:
            self.query.insert(0, topic)
            self.run_search()

    def show_help(self, content: str) -> None:
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", content)
        self.text.tag_add("title", "1.0", "1.end")
        self.text.configure(state="disabled")

    def navigate(self, path: Path, remember: bool = True) -> None:
        if remember:
            self.history.append(self.path)
        self.path = path
        self.items, self.selected = entries(path), None
        shown = "/".join(("", "mylsh", *path.relative_to(ROOT).parts))
        self.location.configure(text=shown)
        self.status.configure(
            text=f"{len(self.items)} items  |  click: help    double-click: open"
        )
        self.canvas.yview_moveto(0)
        self.draw()
        self.show_help(describe(path))

    def back(self) -> None:
        if self.history:
            self.navigate(self.history.pop(), remember=False)

    def up(self) -> None:
        if self.path != ROOT:
            self.navigate(self.path.parent)

    def home(self) -> None:
        self.navigate(ROOT)

    def on_place(self, _event) -> None:
        chosen = self.places.curselection()
        if chosen:
            self.navigate(self.folders[chosen[0]])

    def run_search(self) -> None:
        term = self.query.get().strip()
        if not term:
            return self.navigate(self.path, remember=False)
        self.items, self.selected = search(term), None
        self.location.configure(text=f"search: {term}")
        self.status.configure(text=f"{len(self.items)} results")
        self.canvas.yview_moveto(0)
        self.draw()

    def icon(self, kind: str, x: int, y: int) -> None:
        c = self.canvas
        if kind == "folder":
            c.create_rectangle(x - 26, y - 20, x - 4, y - 10, fill=BLUE, outline="")
            c.create_rectangle(x - 26, y - 14, x + 26, y + 20, fill=BLUE, outline="")
            c.create_rectangle(x - 26, y - 7, x + 26, y + 20, fill="#4f91ff", outline="")
            return
        color = {"module": "#d9dce5", "class": "#f2b84b", "function": GREEN}[kind]
        c.create_polygon(
            x - 18, y - 22, x + 8, y - 22, x + 18, y - 12,
            x + 18, y + 22, x - 18, y + 22, fill=color, outline="",
        )
        label = {"module": "py", "class": "C", "function": "f()"}[kind]
        c.create_text(x, y + 5, text=label, fill=SIDE, font=("TkDefaultFont", 10, "bold"))

    def draw(self) -> None:
        c = self.canvas
        c.delete("all")
        width = max(c.winfo_width(), self.CELL_W)
        self.columns = width // self.CELL_W
        for i, (kind, name, _) in enumerate(self.items):
            row, col = divmod(i, self.columns)
            x, y = col * self.CELL_W + self.CELL_W // 2, row * self.CELL_H + 34
            if i == self.selected:
                c.create_rectangle(
                    x - 62, y - 30, x + 62, y + 62, fill=SEL, outline=BLUE
                )
            self.icon(kind, x, y)
            label = name.split("  (")[0]
            if len(label) > 34:
                label = label[:32] + "..."
            c.create_text(
                x, y + 28, text=label, fill=FG, width=self.CELL_W - 10,
                anchor="n", justify="center", font=("TkDefaultFont", 9),
            )
        rows = -(-len(self.items) // self.columns)
        height = max(rows * self.CELL_H + 20, c.winfo_height())
        c.configure(scrollregion=(0, 0, width, height))

    def index_at(self, event):
        col = int(self.canvas.canvasx(event.x)) // self.CELL_W
        row = int(self.canvas.canvasy(event.y)) // self.CELL_H
        index = row * self.columns + col
        return index if col < self.columns and 0 <= index < len(self.items) else None

    def on_click(self, event) -> None:
        index = self.index_at(event)
        if index is None:
            return
        self.selected = index
        self.draw()
        self.show_help(describe(self.items[index][2]))

    def on_open(self, event) -> None:
        index = self.index_at(event)
        if index is not None and not isinstance(self.items[index][2], tuple):
            self.navigate(self.items[index][2])


def show(topic: str = "") -> None:
    """Open the window and block until it is closed. Prints text if no GUI."""
    try:
        import tkinter as tk

        root = tk.Tk()
    except Exception as error:  # no tkinter, or no display
        print(f"mylsh.man(): cannot open a window ({error}). Showing text help.\n")
        target = locate(topic)
        if target:
            print(describe(target))
        else:
            matches = search(topic)
            for kind, name, _ in matches:
                print(f"{kind:9} {name}")
            if not matches:
                print(f"Nothing found for {topic!r}.")
        return
    ManualWindow(root, topic)
    root.mainloop()
