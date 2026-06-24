from pathlib import Path
from cssmin import cssmin

def minify_css():
    css_dir = Path("app/static/css")
    output_dir = Path("app/static/css_min")

    output_dir.mkdir(exist_ok=True)

    for css_file in css_dir.glob("*.css"):
        with open(css_file, "r", encoding="utf-8") as f:
            minified = cssmin(f.read())

        output_file = output_dir / f"{css_file.stem}.min.css"

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(minified)