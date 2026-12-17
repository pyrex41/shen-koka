"""Prepare verified upstream inputs in the temporary Bifrost checkout."""
import os
from pathlib import Path

v = os.environ["SHEN_KERNEL"]
src = Path(os.environ["BIFROST_KERNEL"])
sha = os.environ["BIFROST_SHA256"]
if (src / "VERSION").read_text().strip() != v:
    raise SystemExit("kernel version mismatch")

import shutil
def replace_tree(source, dest):
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(src / source, dest)

def install_kl(folder):
    for old in folder.glob("*.kl"):
        if old.name != "backend.kl":
            old.unlink()
    for path in (src / "klambda").glob("*.kl"):
        shutil.copy2(path, folder)
    (folder / "PROVENANCE.md").write_text(
        f"ShenOSKernel {v} from Shen-Language/shen-sources tag shen-{v}.\n"
        f"Archive SHA-256 `{sha}`. Local backend.kl, if present, is a port fixture.\n")

install_kl(Path("kernel/klambda"))
for name in ("tests", "extensions"):
    replace_tree(name, Path("kernel") / name)
shutil.copy2(src / "CHANGELOG.md", "kernel")
