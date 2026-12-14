"""Read, validate, and group the people directory."""

import csv
import unicodedata
from pathlib import Path

COLUMNS = {"apellido", "nombre", "categoria"}
CATEGORIES = {
    "investigacion": "Investigación",
    "apoyo": "Personal de apoyo",
    "becas": "Becarias y becarios",
}


def alphabetic_key(name: str) -> str:
    text = unicodedata.normalize("NFC", name.casefold()).replace("ñ", "n~")
    return "".join(
        letter
        for letter in unicodedata.normalize("NFD", text)
        if not unicodedata.combining(letter)
    )


def load_groups(path: Path) -> list[dict]:
    groups = {category: [] for category in CATEGORIES}
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file, strict=True)
        try:
            columns = rows.fieldnames or []
            if len(columns) != len(COLUMNS) or set(columns) != COLUMNS:
                raise ValueError(
                    f"{path}: se esperan las columnas apellido,nombre,categoria"
                )
            for row in rows:
                if None in row or None in row.values():
                    raise ValueError(
                        f"{path}:{rows.line_num}: cantidad de campos incorrecta"
                    )
                last_name = row["apellido"].strip()
                first_name = row["nombre"].strip()
                category = row["categoria"].strip()
                if not last_name and not first_name and not category:
                    continue
                if not last_name or not first_name or category not in groups:
                    raise ValueError(
                        f"{path}:{rows.line_num}: completá apellido y nombre y "
                        f"usá una categoría válida ({', '.join(CATEGORIES)})"
                    )
                groups[category].append((last_name, first_name))
        except csv.Error as error:
            raise ValueError(f"{path}:{rows.line_num}: {error}") from error

    return [
        {
            "id": category,
            "title": CATEGORIES[category],
            "people": sorted(
                people,
                key=lambda person: tuple(map(alphabetic_key, person)),
            ),
        }
        for category, people in groups.items()
        if people
    ]
