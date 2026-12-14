"""Coordinate the site build and copy shared assets."""

from pathlib import Path
from shutil import copy2, copytree

from jinja2 import (
    Environment,
    FileSystemLoader,
    StrictUndefined,
    select_autoescape,
)

from . import index, quienes_somos


def build_site(source: Path, output: Path) -> None:
    """Set up Jinja and call each section's build function."""
    # All pages use the same template directory.
    templates = Environment(
        loader=FileSystemLoader(source),
        autoescape=select_autoescape(["html"]),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )

    # To add a section, import its module and call its build function here.
    index.build(templates, source, output)
    quienes_somos.build(templates, source, output)

    # Copy shared assets once for the entire site.
    copy2(source / "styles.css", output / "styles.css")
    copytree(source / "media", output / "media", dirs_exist_ok=True)
