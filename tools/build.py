import json
import re
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
VARIANTS = (
    ("snow", "snowline"),
    ("clean", "snowline-clean"),
)
MODS = ("usage", "context", "limits")


def minify(css: str) -> str:
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    tokens: list[str] = []

    def stash(match: re.Match[str]) -> str:
        tokens.append(match.group(0))
        return f"__STR_{len(tokens) - 1}__"

    css = re.sub(r'"[^"]*"|\'[^\']*\'', stash, css)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css).replace(";}", "}").strip()
    for i, token in enumerate(tokens):
        css = css.replace(f"__STR_{i}__", token)
    return css


def folder_name(mods: tuple[str, ...]) -> str:
    if not mods:
        return "none"
    return "all" if mods == MODS else "-".join(mods)


def build(variant_key: str, out_slug: str, mods: tuple[str, ...]) -> None:
    theme = json.loads((SRC / "theme.json").read_text(encoding="utf-8"))
    variant = json.loads((SRC / "variants" / f"{variant_key}.json").read_text(encoding="utf-8"))
    if "colors" in variant:
        theme["colors"].update(variant["colors"])

    sources = [
        SRC / "base.css",
        SRC / "variants" / f"{variant_key}.css",
        *(SRC / "mods" / f"{mod}.css" for mod in mods),
    ]
    blocks = [minified for path in sources if (minified := minify(path.read_text(encoding="utf-8")))]
    theme["css"] = "\n".join(blocks)

    header = {
        "version": theme.pop("version"),
        "id": variant["id"],
        "name": variant["name"],
        "appearance": theme.pop("appearance"),
        "author": variant["author"],
        "description": variant["description"],
    }
    output = {**header, **theme}

    target = ROOT / "themes" / folder_name(mods) / f"{out_slug}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(target.relative_to(ROOT))


if __name__ == "__main__":
    for count in range(len(MODS) + 1):
        for mods in combinations(MODS, count):
            for variant_key, out_slug in VARIANTS:
                build(variant_key, out_slug, mods)
