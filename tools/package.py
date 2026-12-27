"""Reproducible ZIP of the reviewed skill only. No dependency downloads."""
import hashlib
from pathlib import Path
import zipfile

REPO = Path(__file__).resolve().parents[1]
ROOT = REPO / "skills/kavri-enterprise-security"
REQUIRED = {
    "SKILL.md", "VERSION", "LICENSE", "checklists/contracts.json",
    "checklists/index.md", "policies/evidencias.md", "policies/privacidade.md",
    "policies/referencias.md", "profiles/README.md", "profiles/catalog.json",
    "scripts/kavri.py", "templates/operacao.md", "templates/relatorio.md",
}


def package(root, destination):
    from json import loads
    for file in [root, *root.rglob("*")]:
        if file.is_symlink():
            raise ValueError("Links are not packaged")
    modules = loads((root / "profiles/catalog.json").read_text(encoding="utf-8"))["modules"]
    paths = REQUIRED | set(modules.values())
    if len(paths) != 31:
        raise ValueError("Unexpected module count")
    version = (root / "VERSION").read_text().strip()
    if version != "2.0.0":
        raise ValueError("Unexpected package version")
    entries = {}
    for name in sorted(paths):
        file = (root / name).resolve()
        if not file.is_relative_to(root.resolve()) or file.relative_to(root.resolve()).as_posix() != name:
            raise ValueError("Invalid path")
        entries[f"{root.name}/{name}"] = file.read_bytes()
    destination.mkdir(parents=True, exist_ok=True)
    output = destination / f"{root.name}-{version}.zip"
    with zipfile.ZipFile(output, "w") as archive:
        for name, content in entries.items():
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content)
    with zipfile.ZipFile(output) as archive:
        if {n: archive.read(n) for n in archive.namelist()} != entries:
            raise ValueError("Invalid archive")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix(".zip.sha256").write_bytes(f"{digest}  {output.name}\n".encode())
    return output


if __name__ == "__main__":
    print(package(ROOT, REPO / "dist"))
