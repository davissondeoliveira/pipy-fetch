"""Parses package entries for the PyPI metadata to be extracted and processed"""

import argparse
import re
from typing import Optional


def parse_package_entry(entry: str) -> tuple[str, Optional[str]]:
    """Parse a pip style package entry into (name, version).

    Examples:
        'requests' -> ('requests', None)
        'requests==2.31.0' -> ('requests', '2.31.0')
        'requests>=2.28,<3.0' -> ('requests', '>=2.28,<3.0')
        'numpy<2.0' -> ('numpy', '<2.0')
    """
    entry = entry.strip().strip('"\'')

    match = re.match(r'^([a-zA-Z0-9._-]+)(.*)', entry)
    if not match:
        raise ValueError(f"Invalid package entry: {entry}")

    name, spec = match.groups()
    version_spec = spec.strip() if spec.strip() else None

    return name, version_spec


def get_package_args():
    """Parse command-line arguments for PyPI package entries."""
    parser = argparse.ArgumentParser(
        description="Fetch PyPI metadata by package entries (supports pip style format)"
    )
    parser.add_argument(
        "entries",
        nargs="+",
        help="Package entries in pip format, examples:\n"
             "                'requests' -> ('requests', None)\n"
             "                'requests==2.31.0' -> ('requests', '2.31.0')\n"
             "                'requests>=2.28,<3.0' -> ('requests', '>=2.28,<3.0')\n"
             "                'numpy<2.0' -> ('numpy', '<2.0')"
    )

    args = parser.parse_args()

    if args.entries:
        args.packages = [parse_package_entry(entry) for entry in args.entries]

    return args
