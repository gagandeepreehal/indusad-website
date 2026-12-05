"""Build the static website docs with the dependencies in docs-theme/requirements.txt."""

from importlib.metadata import distribution
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


SCRIPTS = Path(__file__).resolve().parent
DOCS = SCRIPTS.parent / "docs"
THEME = SCRIPTS / "docs-theme"


def main():
    with TemporaryDirectory(prefix="indus-docs-") as directory:
        root = Path(directory)
        source = root / "source"
        output = root / "html"
        source.mkdir()
        for page in DOCS.glob("*.md"):
            shutil.copy2(page, source / page.name)
        shutil.copy2(THEME / "index.rst", source / "index.rst")

        subprocess.run(
            [sys.executable, "-m", "sphinx", "-W", "-b", "html", "-c", str(THEME),
             "-d", str(root / "doctrees"), str(source), str(output)],
            check=True,
        )
        static = output / "_static"
        # The theme CSS uses css/fonts; Sphinx also emits unused copies in fonts.
        shutil.rmtree(static / "fonts", ignore_errors=True)
        for package, filename in (("sphinx", "LICENSE.rst"), ("sphinx-rtd-theme", "LICENSE")):
            metadata = distribution(package)
            license_file = next(
                path for path in metadata.files if path.parts[-2:] == ("licenses", filename)
            )
            shutil.copy2(license_file.locate(), static / "licenses" / f"{package}.txt")

        for folder in ("_static", "_downloads"):
            target = DOCS / folder
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(output / folder, target)
        for asset in (*output.glob("*.html"), output / "searchindex.js"):
            shutil.copy2(asset, DOCS / asset.name)


if __name__ == "__main__":
    main()
