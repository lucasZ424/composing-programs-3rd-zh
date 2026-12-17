"""Package an existing production build for personal Windows reading."""

import hashlib
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[2]
NOTICES = ROOT / "tools/release/notices"
PACKAGES = (
    "vitepress", "vue", "@vue/runtime-core", "@vue/runtime-dom", "@vue/shared",
    "@vue/reactivity", "@vueuse/core", "@vueuse/shared", "codemirror",
    "biwascheme", "minisearch", "mark.js", "focus-trap", "tabbable", "crelt",
    "style-mod", "w3c-keyname", "mathjax-full", "speech-rule-engine",
    "@fontsource-variable/jetbrains-mono",
)


def add_notices(archive):
    modules = ROOT / "node_modules"
    names = [*PACKAGES]
    for scope in ("@codemirror", "@lezer"):
        names.extend(f"{scope}/{path.name}" for path in sorted((modules / scope).iterdir()) if path.is_dir())

    index = ["# 第三方组件许可", "", "以下为生产站点及其数学渲染主要组件的许可记录。", ""]
    for name in names:
        package = modules / name
        info = json.loads((package / "package.json").read_text(encoding="utf-8"))
        files = sorted(path for path in package.iterdir()
                       if path.is_file() and re.match(r"(?:licen[cs]e|notice|copying)(?:\.|$)", path.name, re.I))
        if name == "biwascheme" and not files:
            files = [NOTICES / "Biwascheme-MIT.txt"]
        if not files:
            raise ValueError(f"No bundled license found for {name}")
        for path in files:
            archive.write(path, f"licenses/{name}/{path.name}")
        index.append(f"- {name} {info['version']} · {info['license']}")
    archive.writestr("licenses/INDEX.md", "\n".join(index) + "\n")


def main():
    site = ROOT / ".vitepress/dist"
    if not (site / "index.html").is_file() or not (site / "en/4/8.html").is_file():
        raise SystemExit("Production files are incomplete. Run bun run build first.")
    version = (ROOT / "VERSION.txt").read_text(encoding="utf-8").split()[0]
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Unexpected version in VERSION.txt")

    output = ROOT / "release-local"
    output.mkdir(exist_ok=True)
    target = output / f"Composing-Programs-Extended-{version}.zip"
    with NamedTemporaryFile(dir=output, suffix=".tmp", delete=False) as temporary:
        scratch = Path(temporary.name)
    try:
        with ZipFile(scratch, "w", compression=ZIP_DEFLATED, compresslevel=6) as archive:
            for file in sorted(site.rglob("*")):
                if file.is_file():
                    archive.write(file, "site/" + file.relative_to(site).as_posix())
            archive.writestr("Start-Reading.cmd",
                             (ROOT / "Start-Reading.cmd").read_text(encoding="utf-8").replace("\n", "\r\n"))
            for relative in ("LICENSE", "VERSION.txt", "tools/release/serve.py"):
                archive.write(ROOT / relative, relative)
            archive.write(ROOT / "tools/release/README-READING.md", "README-READING.md")
            archive.write(ROOT / "project-docs/17-sources-and-licenses.md", "SOURCES-AND-LICENSES.md")
            add_notices(archive)
        scratch.replace(target)
    finally:
        scratch.unlink(missing_ok=True)

    checksum = hashlib.sha256(target.read_bytes()).hexdigest()
    checksum_path = target.with_suffix(".zip.sha256")
    checksum_path.write_text(f"{checksum}  {target.name}\n", encoding="ascii")
    print(f"{target.relative_to(ROOT).as_posix()} · {target.stat().st_size:,} bytes · SHA-256 {checksum}")


if __name__ == "__main__":
    main()
