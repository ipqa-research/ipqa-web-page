"""Commands to build and clean the site from the repository root."""

import argparse
from pathlib import Path
from shutil import rmtree

from jinja2 import TemplateError

from .build import build_site


def main() -> None:
    # argparse reads the terminal command and prepares the help message.
    parser = argparse.ArgumentParser(
        prog="pagebuilder",
        description="Genera el sitio del IPQA. Ejecutá desde el repositorio.",
    )
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("help", help="Muestra esta ayuda.")
    commands.add_parser("build", help="Genera el sitio en build/.")
    commands.add_parser("clean", help="Elimina el directorio build/.")
    args = parser.parse_args()

    # Without a command, show the same help as pagebuilder help.
    if args.command in (None, "help"):
        parser.print_help()
        return

    # Paths are relative to the directory where the command is run.
    source = Path("pagebase")
    output = Path("build")

    try:
        if args.command == "build":
            # The coordinator calls each section's build function.
            build_site(source, output)
            print("Sitio generado en build/")
        elif args.command == "clean":
            # Remove symbolic links without following them.
            if output.is_symlink():
                output.unlink()
            elif output.exists():
                # rmtree removes the generated directory and its contents.
                rmtree(output)
            print("Build limpio. El directorio build/ está eliminado.")
    except (OSError, ValueError, TemplateError) as error:
        # File, data, or template errors exit with status code 1.
        parser.exit(1, f"Error: {error}\n")
