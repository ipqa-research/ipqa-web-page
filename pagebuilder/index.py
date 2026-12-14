"""Build the home page."""

from pathlib import Path

from jinja2 import Environment


def build(templates: Environment, source: Path, output: Path) -> None:
    """Render the home page template and save its HTML."""
    template = templates.get_template("index.html")
    html = template.render(root="./", page="inicio")

    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(html, encoding="utf-8")
