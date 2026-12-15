"""Reject the legacy toolkit bridges in the packaged Zotero extension."""

import sys
from zipfile import ZipFile

with ZipFile(sys.argv[1]) as xpi:
    scripts = [name for name in xpi.namelist() if name.endswith((".js", ".mjs"))]
    if not any(name.startswith("content/scripts/") for name in scripts):
        sys.exit("No bundled plugin script found in the XPI")
    for name in scripts:
        source = xpi.read(name)
        for uri in (b"zotero://plugin", b"zotero://ztoolkit-debug"):
            if uri in source:
                sys.exit(f"Unexpected toolkit bridge in {name}: {uri.decode()}")
