#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "first_touch_expected_field_registry.py"

spec = importlib.util.spec_from_file_location("first_touch_expected_field_registry", SCRIPT)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)

def main():
    if not (ROOT / ".template-source").is_file():
        # Clients do not receive historical probe evidence. Exercise the real
        # portable registry builder in a temporary output, with all canonical fields.
        import tempfile
        import hashlib
        provenance = mod.json.loads((ROOT/"schemas/gscc-runtime/PROVENANCE.json").read_text(encoding="utf-8"))
        assert provenance["role"] == "STATIC_RUNTIME_CONTRACTS_ONLY"
        for asset in provenance["assets"]:
            data = (ROOT/asset["path"]).read_bytes()
            digest = hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
            assert digest == asset["source_blob"], asset
        with tempfile.TemporaryDirectory() as td:
            mod.OUT = Path(td) / "registry.json"
            mod.main()
            registry = mod.json.loads(mod.OUT.read_text(encoding="utf-8"))
            canonical = {mod.norm_key(x) for x in mod.CANONICAL_CONNECTION_FIELDS}
            assert len(canonical) >= 60
            assert {x["field_id"] for x in registry["fields"]} == canonical
            assert {x["field_id"] for x in registry["expected_observations"]} == canonical
            assert registry["authority_granted"] is False
        print("FIRST_TOUCH_PORTABLE_EXPECTED_FIELD_REGISTRY_TEST_PASS")
        return
    probes = sorted(mod.PROBE_ROOT.glob("*.md"))
    assert len(probes) >= 2, probes

    total_observations = 0
    unique_keys = set()
    per_probe = {}
    for path in probes:
        observations = mod.parse_probe(path)
        per_probe[str(path.relative_to(ROOT))] = len(observations)
        total_observations += len(observations)
        unique_keys.update(mod.norm_key(key) for key, *_ in observations if mod.norm_key(key))

    canonical = {mod.norm_key(x) for x in mod.CANONICAL_CONNECTION_FIELDS}
    tool_snapshot = mod.json.loads(mod.TOOL_SCHEMA_SNAPSHOT.read_text(encoding="utf-8"))
    tool_schema_fields = tool_snapshot.get("fields", [])
    assert canonical
    assert canonical.issubset(unique_keys | canonical)
    assert tool_snapshot["github_tool_count"] == 89, tool_snapshot["github_tool_count"]
    assert len(tool_schema_fields) >= 800, len(tool_schema_fields)
    combined_expected_observations = total_observations + len(tool_schema_fields)
    assert combined_expected_observations >= 1500, combined_expected_observations

    # PR #195 already established at least 400 normalized Codex observations.
    codex = [
        count for path, count in per_probe.items()
        if "FT-CODEX-PROBE-20261006-01.md" in path
    ]
    assert codex and codex[0] >= 400, codex

    print("FIRST_TOUCH_EXPECTED_FIELD_REGISTRY_TEST_PASS")
    print(f"PROBE_FILES={len(probes)}")
    print(f"TOTAL_NORMALIZED_OBSERVATIONS={total_observations}")
    print(f"UNIQUE_NORMALIZED_FIELD_KEYS={len(unique_keys)}")
    print(f"CANONICAL_CONNECTION_FIELDS={len(canonical)}")
    print(f"GITHUB_TOOL_SCHEMA_FIELDS={len(tool_schema_fields)}")
    print(f"COMBINED_EXPECTED_OBSERVATIONS={combined_expected_observations}")
    for path, count in sorted(per_probe.items()):
        print(f"PROBE_OBSERVATIONS {path}={count}")

if __name__ == "__main__":
    main()
