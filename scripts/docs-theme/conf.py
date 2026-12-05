import re

project = "INDUS-AD documentation"
extensions = ["myst_parser", "sphinx_rtd_theme"]
html_theme = "sphinx_rtd_theme"
html_theme_options = {"navigation_depth": 2}
html_baseurl = "https://indusad.gagandeepreehal.com/docs/"
html_copy_source = False
html_show_copyright = False
html_static_path = ["static"]
html_css_files = ["indus-docs.css"]
templates_path = ["templates"]
exclude_patterns = ["indus-ad-docs.md"]
myst_heading_anchors = 6


def prepare_markdown(app, docname, source):
    # Register explicit README anchors so internal links and existing URLs resolve.
    source[0] = re.sub(
        r'^<(?:a|span) id="([a-z0-9-]+)"></(?:a|span)>$',
        r'(\1)=',
        source[0],
        flags=re.MULTILINE,
    )
    # MyST interprets relative file links as downloads from the Sphinx source tree.
    # Collateral is already published next to the docs, so link to it directly.
    source[0] = re.sub(
        r"(\]\()\.\./(?=collateral/)",
        lambda match: match[1] + "https://indusad.gagandeepreehal.com/",
        source[0],
    )


def setup(app):
    app.connect("source-read", prepare_markdown)
