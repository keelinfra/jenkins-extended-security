#!/usr/bin/env python3
"""Write an OpenVEX document for one release of this line, from COVERAGE.md.

Scanners match jenkins-core, Remoting and Stapler by version number, so they
report every core advisory published after the base LTS against these builds,
although the fixes are in them. This document says, for each of those CVEs,
that the release has the fix, and where it comes from. Trivy and Grype read it
with --vex and stop reporting those findings. Nothing else is suppressed:
dependency advisories that are not fixed here stay in the scan.

Grype reports Maven findings by GHSA ID, so each CVE also gets its GHSA
aliases, looked up on OSV (https://osv.dev). --offline skips the lookup.

Usage: scripts/openvex.py VERSION REMOTING STAPLER --timestamp ISO8601 [--offline] > out.json
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPO = "keelinfra/jenkins-extended-security"
CORE = "pkg:maven/org.jenkins-ci.main/jenkins-core@{}"
WAR = "pkg:maven/org.jenkins-ci.main/jenkins-war@{}"
REMOTING = "pkg:maven/org.jenkins-ci.main/remoting@{}"
STAPLER = "pkg:maven/org.kohsuke.stapler/stapler@{}"

ADVISORY = re.compile(r"^## (\d{4}-\d{2}-\d{2})$")
CVE = re.compile(r"CVE-\d{4}-\d+")


def advisory_rows(text):
    """Yield (advisory date, issue, [CVE], patch cell) for each core advisory table row."""
    date = None
    for line in text.splitlines():
        m = ADVISORY.match(line)
        if m:
            date = m.group(1)
            continue
        if line.startswith("## "):
            date = None
            continue
        if date is None or not line.startswith("| SECURITY-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        issue, cves, patch = cells[0], CVE.findall(cells[1]), cells[2]
        if cves:
            yield date, issue, cves, patch


def base_rows(text):
    """Yield (issue, [CVE]) for the 'Fixed in the base LTS' table."""
    section = False
    for line in text.splitlines():
        if line.startswith("## "):
            section = line.strip() == "## Fixed in the base LTS"
            continue
        if section and line.startswith("| SECURITY-"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            cves = CVE.findall(cells[1])
            if cves:
                yield cells[0], cves


def ghsa_aliases(cve):
    """GHSA IDs that OSV lists as aliases of a CVE, sorted."""
    url = f"https://api.osv.dev/v1/vulns/{cve}"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return []
        raise
    return sorted(a for a in data.get("aliases", []) if a.startswith("GHSA-"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("version", help="WAR version, e.g. 2.541.3-k5")
    ap.add_argument("remoting", help="Remoting version in the WAR, e.g. 3352.k2541.1")
    ap.add_argument("stapler", help="Stapler version in the WAR, e.g. 2050.k2541.1")
    ap.add_argument("--timestamp", required=True, help="ISO 8601, e.g. the release commit time")
    ap.add_argument("--offline", action="store_true", help="do not look up GHSA aliases")
    ap.add_argument("--coverage", default=Path(__file__).resolve().parent.parent / "COVERAGE.md")
    args = ap.parse_args()

    text = Path(args.coverage).read_text(encoding="utf-8")
    war, core = WAR.format(args.version), CORE.format(args.version)

    def products(patch):
        subs = [core]
        if "remoting/" in patch:
            subs.append(REMOTING.format(args.remoting))
        if "stapler/" in patch:
            subs.append(STAPLER.format(args.stapler))
        # Listed both ways: as the WAR with its jars, and as the jars themselves,
        # because Trivy and Grype match a scanned file at different levels.
        return [{"@id": war, "subcomponents": [{"@id": s} for s in subs]}] + [{"@id": s} for s in subs]

    statements = []
    for date, issue, cves, patch in advisory_rows(text):
        for cve in cves:
            statements.append({
                "vulnerability": {"name": cve},
                "products": products(patch),
                "status": "fixed",
                "status_notes": f"{issue}, Jenkins security advisory {date}: backported in this release as {patch}. "
                                f"See https://github.com/{REPO}/blob/{args.version}/COVERAGE.md",
            })
    for issue, cves in base_rows(text):
        for cve in cves:
            statements.append({
                "vulnerability": {"name": cve},
                "products": products(""),
                "status": "fixed",
                "status_notes": f"{issue}: fixed upstream in the base LTS this line starts from. "
                                f"See https://github.com/{REPO}/blob/{args.version}/COVERAGE.md#fixed-in-the-base-lts",
            })
    if not statements:
        sys.exit("no CVEs found in COVERAGE.md")

    seen = set()
    for s in statements:
        name = s["vulnerability"]["name"]
        if name in seen:
            sys.exit(f"{name} listed twice in COVERAGE.md")
        seen.add(name)
        if not args.offline:
            aliases = ghsa_aliases(name)
            if aliases:
                s["vulnerability"]["aliases"] = aliases
            else:
                print(f"warning: no GHSA alias on OSV for {name}", file=sys.stderr)

    doc = {
        "@context": "https://openvex.dev/ns/v0.2.0",
        "@id": f"https://github.com/{REPO}/releases/download/{args.version}/jenkins.war.openvex.json",
        "author": f"https://github.com/{REPO}",
        "role": "Maintainer of these builds (not the Jenkins project)",
        "timestamp": args.timestamp,
        "version": 1,
        "tooling": f"https://github.com/{REPO}/blob/{args.version}/scripts/openvex.py",
        "statements": statements,
    }
    json.dump(doc, sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
