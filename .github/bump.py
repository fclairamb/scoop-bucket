"""Bump the bucket manifests to the latest fclairamb/solidping release.

Each manifest maps to its Windows asset and the checksums file listing it.
When something changed, writes the commit message to the "message" step output.
"""
import json, os, subprocess, sys, urllib.request

MANIFESTS = {
    "bucket/solidping.json": ("solidping-windows-amd64.zip", "solidping-checksums.txt"),
    "bucket/solidping-client.json": ("sp-windows-amd64.zip", "sp-checksums.txt"),
}

tag = subprocess.check_output(
    ["gh", "release", "view", "-R", "fclairamb/solidping", "--json", "tagName", "-q", ".tagName"],
    text=True).strip()
version = tag.lstrip("v")
base = f"https://github.com/fclairamb/solidping/releases/download/{tag}"

bumped = []
for path, (asset, checksums) in MANIFESTS.items():
    with open(path) as f:
        manifest = json.load(f)
    if manifest["version"] == version:
        print(f"{path}: up to date ({version})")
        continue
    sums = urllib.request.urlopen(f"{base}/{checksums}").read().decode()
    digest = next((line.split()[0] for line in sums.splitlines() if line.endswith(" " + asset)), None)
    if not digest:
        sys.exit(f"no checksum for {asset} in {checksums} of {tag}")
    manifest["version"] = version
    manifest["architecture"]["64bit"]["url"] = f"{base}/{asset}"
    manifest["architecture"]["64bit"]["hash"] = digest
    with open(path, "w") as f:
        json.dump(manifest, f, indent=4)
        f.write("\n")
    bumped.append(os.path.basename(path).removesuffix(".json"))
    print(f"{path}: bumped to {version}")

if bumped and os.environ.get("GITHUB_OUTPUT"):
    with open(os.environ["GITHUB_OUTPUT"], "a") as f:
        f.write(f"message={', '.join(bumped)}: update to {version}\n")
