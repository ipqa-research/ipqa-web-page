"""Generate HTML and copy styles for the Quiénes somos section."""

from pathlib import Path
from shutil import copy2

from jinja2 import Environment

from .read_people import load_groups


def render(templates: Environment, source: Path) -> str:
    """Read the directory and render the section template."""
    people = load_groups(source / "quienes_somos" / "personas.csv")
    template = templates.get_template("quienes_somos/index.html")
    
    return template.render(
        root="../",
        page="quienes_somos",
        groups=people,
    )


def build(templates: Environment, source: Path, output: Path) -> None:
    """Build the section inside the site's output directory."""
    # Prepare the content before writing files.
    html = render(templates, source)

    section_output = output / "quienes_somos"
    section_output.mkdir(parents=True, exist_ok=True)
    (section_output / "index.html").write_text(html, encoding="utf-8")

    # Each section also copies its own styles.
    copy2(
        source / "quienes_somos" / "styles.css",
        section_output / "styles.css",
    )
