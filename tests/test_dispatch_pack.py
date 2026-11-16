"""export_dispatch_pack: the client-side HPC handoff contract."""

import json

from mcp_server.dispatch import _PACK_MAX_BYTES, _PACK_MAX_FILES, export_dispatch_pack


def test_pack_shape_and_caps():
    pack = export_dispatch_pack()["dispatch_pack"]
    assert pack["name"] == "tools"
    assert pack["server"] == "spectra-mcp-server"
    assert 0 < pack["file_count"] <= _PACK_MAX_FILES
    assert 0 < pack["bytes"] <= _PACK_MAX_BYTES
    assert pack["file_count"] == len(pack["files"])
    json.dumps(pack)


def test_paths_are_safe_and_rooted():
    files = export_dispatch_pack()["dispatch_pack"]["files"]
    for rel in files:
        assert rel.startswith("tools/"), rel
        assert not rel.startswith("/"), rel
        parts = rel.split("/")
        assert all(p and p != ".." and not p.startswith(".") for p in parts), rel
        assert "__pycache__" not in rel, rel
    assert "tools/cosmology.py" in files
    assert "tools/__init__.py" in files


def test_manifest_matches_kernels():
    kernels = export_dispatch_pack()["dispatch_pack"]["kernels"]
    assert "run_class" in kernels
    pk = kernels["run_class"]
    assert pk["function"] == "cosmology.run_class"
    assert "classy" in pk["pip_deps"]
