"""Prepare verified upstream inputs in the temporary Bifrost checkout."""
import os
from pathlib import Path

v = os.environ["SHEN_KERNEL"]
src = Path(os.environ["BIFROST_KERNEL"])
sha = os.environ["BIFROST_SHA256"]
if (src / "VERSION").read_text().strip() != v:
    raise SystemExit("kernel version mismatch")

import shutil
dest = Path("kernels") / v
tree = dest / "kernel"
if v == "43.1" or dest.exists():
    raise SystemExit("already bundled")
shutil.copytree(src / "klambda", tree / "klambda")
shutil.copytree(src / "tests", tree / "tests")
shutil.copy2(src / "LICENSE.txt", tree)
shutil.copy2(src / "VERSION", tree)
if (tree / "klambda/backend.kl").exists():
    raise SystemExit("review collision with the local backend")
shutil.copy2("kernel/klambda/backend.kl", tree / "klambda")
(tree / "PROVENANCE.md").write_text(
    f"ShenOSKernel {v} from Shen-Language/shen-sources tag shen-{v}.\n"
    f"Archive SHA-256 `{sha}`. backend.kl is the port fixture.\n")
shutil.copytree("compat", dest / "compat")
