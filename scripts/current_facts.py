"""Generate public fact lookups using a reviewed source location, preserving its scope."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PROFILE_REPO = "https://github.com/sunyuzheng/yuzheng-profile"
PROFILE_PATH = "corpus/profile/yuzheng-career.md"
PROFILE_PIN = "config/public-career-snapshot.json"
FACTS_PATH = "catalog/current-facts.json"
CAREER_CATALOG = "catalog/profile-records.jsonl"
RETAINED = "LicenseRef-Original-Rights-Retained"


def encoded(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def project_profile(raw, commit, date):
    if not re.fullmatch(r"[a-f0-9]{40}", commit):
        raise ValueError("profile reference must be an immutable Git commit")
    roles = []
    for row in json.loads(raw)["career"]:
        role = {k: row[k] for k in ("organization", "role", "stability")}
        # For this relationship the public owner's expanded version carries its chronology.
        if row["organization"] == "Statsig":
            role["detail"] = row["detail"]
            role["expanded_zh"] = row["expression_context"]["expanded_zh"]
        roles.append(role)
    return {"commit": commit, "commit_date": date, "facts_file_sha256": hashlib.sha256(raw).hexdigest(), "career": roles}


def fetch_profile(commit):
    if not re.fullmatch(r"[a-f0-9]{40}", commit):
        raise ValueError("supply a full public commit SHA")
    url = f"https://raw.githubusercontent.com/sunyuzheng/yuzheng-profile/{commit}/facts.json"
    with urlopen(f"https://api.github.com/repos/sunyuzheng/yuzheng-profile/commits/{commit}", timeout=20) as r:
        metadata = json.load(r)
    if metadata["sha"] != commit:
        raise ValueError("profile revision mismatch")
    with urlopen(url, timeout=20) as r:
        return project_profile(r.read(), commit, metadata["commit"]["committer"]["date"][:10])


def profile_outputs(pin, rules):
    revision = pin["commit"]
    if not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("invalid profile revision")
    url = f"{PROFILE_REPO}/blob/{revision}/facts.json"
    note = "来自立正公开履历 facts.json 的 career 记录。任职与收购时间以该版本所载为准。"
    meta = dict(id="yuzheng-career", title="立正的学历、职业经历和公司关系", author="Yuzheng Sun",
                publisher="Yuzheng Sun", original_author="Yuzheng Sun", published_at=pin["commit_date"],
                publication_date_provenance="profile repository revision date", content_status="current",
                rights_scope="first-party", license=RETAINED, content_origin="yuzheng-published-text",
                generation_method="structured-projection", evidence_role="published-source",
                yuzheng_stance_weight="direct-with-quotation-boundaries", language="zh/en",
                source_visibility="public", text_access="public", source_type="profile-record",
                source_url=url, source_family=f"{PROFILE_REPO}/blob/main/facts.json",
                source_context=note, attribution_note=note, data_layer="raw")
    if set(pin) != {"commit", "commit_date", "facts_file_sha256", "career"} or not re.fullmatch(r"[a-f0-9]{64}", pin["facts_file_sha256"]):
        raise ValueError("invalid public profile snapshot")
    for row in pin["career"]:
        allowed = {"organization", "role", "stability"}
        if row.get("organization") == "Statsig":
            allowed |= {"detail", "expanded_zh"}
        if set(row) != allowed:
            raise ValueError("unexpected or incomplete public profile fields")
    rows = {row["organization"]: row for row in pin["career"]}
    if len(rows) != len(pin["career"]) or set(rows) != set(rules):
        raise ValueError("profile organizations changed; review career routing")
    body, facts = [], []
    for organization, rule in rules.items():
        role = rows[organization]
        if role["stability"] not in ("durable", "current") or not role["role"].strip():
            raise ValueError(f"profile scope/role missing for {organization}")
        scope = "current" if role["stability"] == "current" else "record"
        if rule["facet"] == "education":
            value = f"立正的学历记录为 {organization}, {role['role']}。"
        else:
            tense = "在" if scope == "current" else "曾在"
            value = f"立正{tense} {organization} 任 {role['role']}。"
        if role.get("expanded_zh"):
            # The public expanded wording often repeats the title before the chronology.
            # Keep the complete wording whenever the chronology is not a self-contained clause.
            expanded = role["expanded_zh"]
            _, separator, event = expanded.partition("；")
            value += (event if separator and event.startswith("立正离开后，") else expanded).rstrip("。") + "。"
        body.append(f"## {organization}\n\n{value}")
        facts.append({**rule, "scope": scope, "value": value, "as_of": pin["commit_date"],
                      "source": {"path": PROFILE_PATH, "url": url, "quote": value}})
    front = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k,v in meta.items())
    doc = f"---\n{front}\n---\n\n# {meta['title']}\n\n" + "\n\n".join(body) + "\n"
    catalog = {k:v for k,v in meta.items() if k != "source_url"}
    catalog.update(url=url, corpus_path=PROFILE_PATH, full_text_included=True)
    return facts, {PROFILE_PATH: doc, CAREER_CATALOG: json.dumps(catalog, ensure_ascii=False, sort_keys=True) + "\n"}


def course_value(markdown, heading, prefix, unit):
    # Match a unique section and sentence/line. Changed or repeated anchors require review.
    sections = re.split(r"(?m)^#{1,6} (.+)$", markdown)
    blocks = [sections[i+1] for i in range(1,len(sections),2) if sections[i] == heading]
    if len(blocks) != 1:
        raise ValueError(f"expected one course section {heading!r}, found {len(blocks)}")
    lines = [s.strip().removeprefix("- ") for s in blocks[0].splitlines() if s.strip()]
    if unit == "sentence":
        lines = [part for line in lines for part in re.split("(?<=。)", line) if part]
    elif unit != "line":
        raise ValueError(f"unknown fact selector {unit}")
    matches = [line for line in lines if line.startswith(prefix)]
    if len(matches) != 1 or len(matches[0]) > 500:
        raise ValueError(f"review course selector {heading!r}/{prefix!r}: {len(matches)} matches")
    return matches[0]


def outputs(root):
    policy = json.loads((root / "config/current-fact-routes.json").read_text())
    pages = {r["key"]:r for r in json.loads((root/"config/course-pages-policy.json").read_text())["pages"]}
    facts, files = profile_outputs(json.loads((root/PROFILE_PIN).read_text()), policy["career"])
    binding = json.loads((root/"config/course-fact-owner.json").read_text())
    if binding.get("schema_version") != 1 or set(binding["values"]) != {r["id"] for r in policy["courses"]}:
        raise ValueError("course owner and published fact IDs differ")
    for route in policy["courses"]:
        rule = route.copy()
        key, heading, prefix, unit = rule.pop("selector")
        page = pages[key]
        path = f"corpus/course-pages/{key}.md"
        value = course_value((root/path).read_text(), heading, prefix, unit)
        if hashlib.sha256(value.encode("utf-8")).hexdigest() != binding["values"][rule["id"]]:
            raise ValueError(f"{rule['id']}: published wording differs from course owner; reconcile and export bindings")
        facts.append({**rule, "value": value, "as_of": page["snapshot_at"],
                      "source": {"path":path, "quote":value,"url":page["source_url"]}})
    if len({r["id"] for r in facts}) != len(facts):
        raise ValueError("duplicate current fact id")
    for fact in facts:
        if not fact["aliases"] or not fact["match_terms"] or fact["scope"] not in {"current","record","legacy"}:
            raise ValueError(f"invalid fact route {fact['id']}")
    files[FACTS_PATH] = encoded({"schema_version":1, "facts": facts})
    return files


def sync(root, *, write=False):
    for name, content in outputs(root).items():
        file = root/name
        if write:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(content)
        elif not file.is_file() or file.read_text() != content:
            raise ValueError(f"{name} differs from its source; regenerate the release")


def check_published(root):
    """Read the live public surfaces. Compare the fact windows only; never update a release."""
    import import_course_pages
    routes = json.loads((root/"config/current-fact-routes.json").read_text())["courses"]
    current = {r["id"]:r["value"] for r in json.loads((root/FACTS_PATH).read_text())["facts"]}
    pages = import_course_pages.load_policy(root/"config/course-pages-policy.json")["pages"]
    changed = []
    for page in pages:
        with urlopen(Request(page["fetch_url"], headers={"User-Agent": "lizheng-open-context course-page import"}), timeout=25) as response:
            text = import_course_pages.extract(response.read().decode("utf-8"), page)
        for route in routes:
            key, heading, prefix, unit = route["selector"]
            if key == page["key"] and course_value(text, heading, prefix, unit) != current[route["id"]]:
                changed.append(route["id"])
    with urlopen("https://api.github.com/repos/sunyuzheng/yuzheng-profile/commits/main", timeout=20) as response:
        commit = json.load(response)["sha"]
    if fetch_profile(commit)["career"] != json.loads((root/PROFILE_PIN).read_text())["career"]:
        changed.append("yuzheng-profile/career")
    if changed:
        raise ValueError("Published facts changed: " + ", ".join(changed))
    print(f"Verified {len(routes)} published course facts and public career fields at {commit[:12]}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile-ref", help="compare canonical public career fields at this commit")
    parser.add_argument("--apply", action="store_true", help="save reviewed local files")
    parser.add_argument("--check-published", action="store_true", help="compare the released facts with current public pages and profile main")
    args = parser.parse_args()
    if args.check_published and (args.apply or args.profile_ref):
        parser.error("--check-published is read-only; use it separately")
    if args.profile_ref:
        candidate = fetch_profile(args.profile_ref)
        if args.apply:
            (ROOT/PROFILE_PIN).write_text(encoded(candidate))
        elif json.loads((ROOT/PROFILE_PIN).read_text())["career"] != candidate["career"]:
            raise SystemExit("Published profile career fields changed; review and import the new revision.")
    sync(ROOT, write=args.apply)
    if args.check_published:
        check_published(ROOT)
