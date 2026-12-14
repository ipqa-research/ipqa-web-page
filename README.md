# IPQA website

Website of the Instituto de Investigación y Desarrollo en Ingeniería de
Procesos y Química Aplicada (IPQA, UNC–CONICET).

The site is generated with Python and Jinja templates and hosted on GitHub
Pages. The current sections are the home page and **Quiénes somos**, which
includes a directory of institute members maintained in a CSV file.

## Getting started

Use the Python environment named `ipqa` for all development commands.
From the repository root, activate it with virtualenvwrapper and install the
package in editable mode.

```bash
workon ipqa
python -m pip install -e .
```

Editable installation makes changes to the Python source available immediately.
Run the installation again when dependencies or CLI entry points change.

## CLI

Run these commands from the repository root with `ipqa` active.

| Command | Purpose |
| --- | --- |
| `pagebuilder help` | Show the available commands. |
| `pagebuilder build` | Generate the website in `build/`. |
| `pagebuilder clean` | Remove `build/` and its contents. |

Running `pagebuilder` without a command also displays the help message.
To rebuild from an empty output directory, run `pagebuilder clean` followed by
`pagebuilder build`.

To preview the generated site locally, run the following commands and open
[localhost](http://127.0.0.1:8000/).

```bash
pagebuilder build
python -m http.server 8000 --bind 127.0.0.1 --directory build
```

After editing source files, run `pagebuilder build` again and refresh the
browser. Stop the preview server with `Ctrl+C`.

## Project structure

The two source directories have complementary responsibilities.

- **`pagebuilder/`** is the Python package. It contains the CLI, build
  coordination, data readers, and the code that generates each section.
- **`pagebase/`** contains Jinja HTML templates, CSS, images, and editable
  content such as CSV files.

Each section has a matching directory in both locations. On the Python side,
that directory is a package containing the section's build function and any
supporting modules. On the template side, it contains the section's layout,
styles, and data. The home page lives directly at the top level.

```text
pagebuilder/
├── __init__.py
├── cli.py
├── build.py                    # Coordinates the site build
├── index.py                    # Builds the home page
└── quienes_somos/
    ├── __init__.py
    ├── build.py                # Builds this section
    └── read_people.py          # Reads and groups the CSV records

pagebase/
├── base.html                   # Shared layout and navigation
├── index.html                  # Home page template
├── styles.css                  # Shared and home page styles
├── media/                      # Shared images
└── quienes_somos/
    ├── index.html              # Section template
    ├── styles.css              # Section styles
    └── personas.csv            # Editable member directory

build/                          # Generated website
```

Edit files in `pagebuilder/` and `pagebase/`. Treat `build/` as generated
output that can be deleted and recreated.

### Build flow

The CLI calls `build_site(source, output)` in `pagebuilder/build.py`.
This coordinator creates the shared Jinja environment, calls each section's
`build(templates, source, output)` function, and copies shared assets.

Each section owns its build steps. For example, `quienes_somos/build.py`
reads the member directory through `read_people.py`, renders its template,
writes its HTML, and copies its CSS to `build/quienes_somos/`.

The function arguments have the same meaning across sections.

| Argument | Meaning |
| --- | --- |
| `templates` | Shared Jinja environment used to load and render templates. |
| `source` | Root directory of the templates and content, currently `pagebase/`. |
| `output` | Root directory of the generated site, currently `build/`. |

### Adding a section

1. Create `pagebase/<section>/` with its `index.html`, styles, and content.
   Extend `base.html` to reuse the shared page layout.
2. Create `pagebuilder/<section>/` with `__init__.py` and `build.py`.
   Implement `build(templates, source, output)` and export it from
   `__init__.py`. Keep any data-reading helpers in that package.
3. Import the section in `pagebuilder/build.py` and call its `build`
   function alongside the existing sections.
4. Add its navigation link in `pagebase/base.html`, then build and preview
   the site.

Keep the coordinator focused on calling section builders. Put section-specific
processing in the corresponding package. Use English identifiers, comments,
and docstrings, with descriptive module names such as `read_people.py`.
Section names may remain in Spanish.

## Editing the member directory

Edit `pagebase/quienes_somos/personas.csv` using UTF-8 encoding and
comma-separated values. Keep the header `apellido,nombre,categoria` and use
one row per person.

| CSV category | Displayed group |
| --- | --- |
| `investigacion` | Investigación |
| `apoyo` | Personal de apoyo |
| `becas` | Becarias y becarios |

The builder validates the records and sorts each group by surname and given
name. Run `pagebuilder build` after saving changes.

The initial directory was imported from the
[previous website](https://ipqa.unc.edu.ar/es/institucional/quienes-somos/).
The home page reuses a
[laboratory photograph from IPQA](https://ipqa.unc.edu.ar/wp-content/blogs.dir/29/files/sites/29/2019/04/Slider_lab_01.jpg).

## Deployment

The workflow in `.github/workflows/pages.yml` creates an `ipqa` environment,
installs the package, runs `pagebuilder build`, and publishes `build/` to
GitHub Pages on pushes to `main`. It can also be triggered manually from the
repository's **Actions** tab.

In the repository settings, select **GitHub Actions** under
**Settings → Pages → Build and deployment → Source**. The site uses relative
links so it can be served under the repository path on GitHub Pages.
