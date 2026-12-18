from pathlib import Path


SOURCE_HTML = Path(__file__).resolve().with_name("html.dicovery list.html")
OUTPUT_HTML = Path(__file__).resolve().with_name("discovery_list_generated.html")


def generate_html(source_path: Path = SOURCE_HTML, output_path: Path = OUTPUT_HTML) -> Path:
    """Write a standalone copy of the interactive discovery reference."""
    html = source_path.read_text(encoding="utf-8")

    if not html.lstrip().lower().startswith("<!doctype html>") or "</html>" not in html.lower():
        raise ValueError(f"{source_path} does not contain a complete HTML document")

    output_path.write_text(html, encoding="utf-8")
    return output_path


if __name__ == "__main__":
    generated_path = generate_html()
    print(f"Generated {generated_path}")