"""Getting package's metadata from PyPI"""


from typing import Optional
from pathlib import Path
import json
import requests

from pipy_fetch.parse_entry import get_package_args


def get_package_url(package_name: str, package_version: Optional[str] = None):
    """Construct the URL for the PyPI package metadata."""
    if package_version:
        return f"https://pypi.org/pypi/{package_name}/{package_version}/json"
    return f"https://pypi.org/pypi/{package_name}/json"


def get_package_metadata(package_name: str, package_version: Optional[str] = None):
    """Fetch PyPI package metadata as a JSON object."""
    url = get_package_url(package_name, package_version)
    response = requests.get(url, timeout=30)
    if response.status_code == 200:
        return response.json()
    else:
        raise ValueError(
            f"Failed to fetch package {package_name} - version {package_version} "
            f"metadata: {response.status_code}"
        )


def export_metadata(metadata: dict):
    """Save PyPI package metadata."""
    Path(f"{metadata['info']['name']}_{metadata['info']['version']}_metadata.json").write_text(
        json.dumps(metadata, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

def main():
    """Entry point for the script."""
    args = get_package_args()
    for package_name, package_version in args.packages:
        metadata = get_package_metadata(package_name, package_version)
        export_metadata(metadata)

if __name__ == "__main__":
    main()
