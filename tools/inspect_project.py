"""Extract non-sensitive Unity configuration facts; no external dependencies."""
import argparse
import collections
import json
from pathlib import Path
import re


def inspect(root):
    manifest = json.loads((root / "Packages/manifest.json").read_text(encoding="utf-8-sig"))
    dependencies = {}
    for name, version in manifest["dependencies"].items():
        dependencies[name] = "external installation required" if version.startswith("file:") else version
    version_text = (root / "ProjectSettings/ProjectVersion.txt").read_text(encoding="utf-8-sig")
    version = re.search(r"m_EditorVersion: (.+)", version_text).group(1).strip()
    scene = root / "Assets/Scenes/SampleScene.unity"
    text = scene.read_text(encoding="utf-8-sig")
    object_names = sorted(set(re.findall(r"^  m_Name: (.+)$", text, re.MULTILINE)))
    # Only count components and report allowlisted public object names.
    safe_names = {"Directional Light", "Environment", "Lighting", "UI", "XR Origin (XR Rig)", "AR Session"}
    return {
        "editor_version": version,
        "dependencies": dependencies,
        "scene": {"path": "Assets/Scenes/SampleScene.unity",
                  "yaml_object_count": len(re.findall(r"^--- !u!", text, re.MULTILINE)),
                  "known_object_names": sorted(set(n.strip() for n in object_names) & safe_names)},
        "verification": "Static extraction only; no compile or device test. Local SDK paths omitted."
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(inspect(args.project), indent=2) + "\n", encoding="utf-8")
