"""Generate the profile SVGs from templates using the repository owner name."""

import os
import re
from pathlib import Path

TEMPLATE_TO_OUTPUT = {
    Path("templates/dark.template.svg"): Path("dark.svg"),
    Path("templates/light.template.svg"): Path("light.svg"),
}
PLACEHOLDER_PATTERN = re.compile(r"\{\{[A-Z_0-9]+\}\}")


def update_svg_files(username: str) -> None:
    for template_path, output_path in TEMPLATE_TO_OUTPUT.items():
        if not template_path.is_file():
            raise FileNotFoundError(f"SVG template not found: {template_path}")

        content = template_path.read_text(encoding="utf-8")
        updated = content.replace("{{USERNAME}}", username)
        remaining = PLACEHOLDER_PATTERN.findall(updated)
        if remaining:
            raise ValueError(f"Unresolved placeholders in {template_path}: {remaining}")

        output_path.write_text(updated, encoding="utf-8")
        print(f"Generated {output_path} from {template_path}")


def main() -> None:
    username = os.environ.get("USER_NAME")
    if not username:
        raise SystemExit("ERROR: USER_NAME environment variable is required.")

    update_svg_files(username)


if __name__ == "__main__":
    main()
