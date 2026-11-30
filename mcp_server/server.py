
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Personal File Assistant")



BASE_DIR = (
    Path(__file__).resolve().parent.parent / "sample_files"
)

ALLOWED_EXTENSIONS = {".txt", ".md", ".py"}


def get_safe_file(filename: str) -> Path:
    """Validate and resolve a file inside the allowed directory."""

    BASE_DIR.mkdir(parents=True, exist_ok=True)

    path = (BASE_DIR / filename).resolve()

    if not path.is_relative_to(BASE_DIR.resolve()):
        raise ValueError("Access outside sample directory is forbidden")

    if not path.is_file():
        raise FileNotFoundError("File not found")

    if path.suffix.lower() not in ALLOWED_EXTENSIONS:
        raise ValueError("Unsupported file type")

    return path


@mcp.tool()
def list_files() -> list[str]:
    """List allowed files."""

    BASE_DIR.mkdir(parents=True, exist_ok=True)

    return [
        f.name for f in BASE_DIR.iterdir()
        if f.is_file()
        and f.suffix.lower() in ALLOWED_EXTENSIONS
    ]


@mcp.tool()
def search_files(keyword: str) -> list[str]:
    """Search files by filename."""

    return [
        name for name in list_files()
        if keyword.lower() in name.lower()
    ]


@mcp.tool()
def read_file(filename: str) -> str:
    """Read contents of an allowed text file."""

    file_path = get_safe_file(filename)

    if file_path.stat().st_size > 1_000_000:
        raise ValueError("File exceeds 1 MB limit")

    return file_path.read_text(encoding="utf-8")


@mcp.tool()
def search_file_content(keyword: str) -> list[dict]:
    """Search for a keyword inside allowed files."""

    results = []

    for filename in list_files():

        path = get_safe_file(filename)
        content = path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        for line_number, line in enumerate(
            content.splitlines(), start=1
        ):
            if keyword.lower() in line.lower():
                results.append({
                    "filename": filename,
                    "line": line_number,
                    "content": line.strip()
                })

    return results


@mcp.tool()
def get_file_info(filename: str) -> dict:
    """Get file metadata."""

    path = get_safe_file(filename)

    return {
        "filename": path.name,
        "extension": path.suffix,
        "size_bytes": path.stat().st_size,
        "last_modified": path.stat().st_mtime
    }


if __name__ == "__main__":
    mcp.run()