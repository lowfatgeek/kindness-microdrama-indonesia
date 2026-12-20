#!/usr/bin/env python3
"""Portable, approved-only story storage and conservative lexical similarity checks."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unicodedata
import uuid
from contextlib import contextmanager

SCHEMA = 1
STORY_FIELDS = (
    "premise", "initial_conflict", "kindness_act", "impact_bridge",
    "transformation", "future_conflict", "payoff", "twist", "motif", "callback",
)
CORE_FIELDS = ("premise", "initial_conflict", "kindness_act", "transformation", "payoff")
CHAR_FIELDS = (
    "occupation", "relationship", "personality", "goal", "background",
    "life_path", "distinctive_traits",
)
REQUIRED = (
    "title", "story_pattern", "narrative_structure", "hook", "premise",
    "setting", "initial_conflict", "kindness_act", "impact_bridge", "transformation",
    "time_gap", "payoff", "synopsis", "beat_sheet", "screenplay", "quality_review",
    "novelty_review",
)
ABSENT = {"", "none", "null", "tidak ada", "n/a", "na", "-", "tidak relevan"}
STOP = set("yang dan di ke dari untuk dengan pada itu ini si sang sebuah seorang "
           "menjadi sebagai dalam oleh adalah ia dia mereka akan telah sudah "
           "kemudian lalu the a an to in of and".split())


class RegistryError(Exception):
    pass


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def good(value):
    return isinstance(value, str) and value.strip().casefold() not in ABSENT


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False)


def digest(obj):
    return hashlib.sha256(canonical(obj).encode("utf-8")).hexdigest()


def read_json(path):
    try:
        with path.open(encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        raise RegistryError(f"Cannot read {path}: {e}") from e


def write_atomic(path, value):
    tmp = None
    try:
        fd, name = tempfile.mkstemp(prefix=".registry-", suffix=".tmp", dir=path.parent)
        tmp = Path(name)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            json.dump(value, f, ensure_ascii=False, indent=2, allow_nan=False)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
        tmp = None
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


@contextmanager
def write_lock(directory):
    lock = directory / ".write-lock"
    try:
        lock.mkdir()
    except FileExistsError as e:
        raise RegistryError("Registry write locked; inspect active writer, do not overwrite. "
                            f"Lock: {lock}") from e
    try:
        yield
    finally:
        lock.rmdir()


def resolve_workspace(raw):
    root = Path(raw).expanduser().resolve()
    if not root.is_dir():
        raise RegistryError(f"Channel workspace must already exist: {root}")
    # Prevent runtime data under the installed skill directory, including symlinks.
    installed = Path(__file__).resolve().parent.parent
    target = (root / "story_registry").resolve()
    if installed == target or installed in target.parents:
        raise RegistryError("Registry must live outside the installed skill.")
    if target.parent != root:
        raise RegistryError("story_registry must resolve inside its canonical workspace.")
    path = target / "registry.json"
    if path.is_symlink():
        raise RegistryError("Registry file must not be a symlink.")
    return target, path


def validate_registry(data):
    if not isinstance(data, dict) or data.get("schema_version") != SCHEMA:
        raise RegistryError("Unsupported or malformed registry schema; preserve existing file.")
    if not isinstance(data.get("stories"), list) or not good(data.get("created_at")):
        raise RegistryError("Registry has no valid stories list or creation timestamp.")
    ids = set()
    for story in data["stories"]:
        if not isinstance(story, dict):
            raise RegistryError("Malformed story record.")
        sid = story.get("story_id")
        if not isinstance(sid, str) or not re.fullmatch(r"ST-[0-9a-f]{16}", sid) or sid in ids:
            raise RegistryError("Invalid or repeated story ID.")
        ids.add(sid)
        versions = story.get("versions")
        if not isinstance(versions, list) or not versions or not good(story.get("created_at")):
            raise RegistryError(f"Invalid history for {sid}.")
        for i, version in enumerate(versions, 1):
            if (not isinstance(version, dict) or version.get("version") != i
                    or not good(version.get("approved_at")) or not good(version.get("approval"))
                    or not isinstance(version.get("candidate"), dict)
                    or version.get("content_hash") != digest(version["candidate"])):
                raise RegistryError(f"Malformed or altered approved version {sid} v{i}.")
            validate_candidate(version["candidate"], complete=True)
    return data


def load_registry(path):
    if not path.is_file():
        raise RegistryError("Registry not found. Locate existing history or explicitly initialize a new channel.")
    return validate_registry(read_json(path))


def validate_candidate(candidate, complete=False):
    if not isinstance(candidate, dict):
        raise RegistryError("Candidate must be a JSON object.")
    missing = [field for field in (REQUIRED if complete else CORE_FIELDS)
               if not good(candidate.get(field))]
    if missing:
        raise RegistryError("Missing concrete candidate fields: " + ", ".join(missing))
    for field in STORY_FIELDS:
        if field in candidate and not isinstance(candidate[field], str):
            raise RegistryError(f"{field} must be a string.")
    chars = candidate.get("characters")
    if not isinstance(chars, list) or len(chars) < 2:
        raise RegistryError("Candidate needs at least two concrete main character profiles.")
    for i, char in enumerate(chars, 1):
        if not isinstance(char, dict):
            raise RegistryError(f"Character {i} must be a JSON object.")
        fields = (("name", "age") + CHAR_FIELDS if complete else
                  ("relationship", "occupation", "life_path", "distinctive_traits"))
        absent = [key for key in fields if not good(char.get(key))]
        if absent:
            raise RegistryError(f"Character {i} missing: {', '.join(absent)}")
        roles = char.get("roles")
        if not isinstance(roles, list) or not roles or not all(good(r) for r in roles):
            raise RegistryError(f"Character {i} needs a nonempty roles list.")
        for field in CHAR_FIELDS:
            if field in char and not isinstance(char[field], str):
                raise RegistryError(f"Character {i}.{field} must be a string.")
    if complete:
        duration = candidate.get("target_duration_seconds")
        if isinstance(duration, bool) or not isinstance(duration, (int, float)) or not (duration > 0):
            raise RegistryError("Positive target_duration_seconds required.")
    canonical(candidate)  # Reject invalid JSON values like NaN.
    return candidate


def words(value):
    if not good(value):
        return set()
    s = unicodedata.normalize("NFKC", value).casefold()
    return set(re.findall(r"[^\W_]+", s, flags=re.UNICODE)) - STOP


def similarity(a, b):
    x, y = words(a), words(b)
    if not x or not y:
        return 0.0
    return len(x & y) / len(x | y)


def character_matches(candidate, old):
    results = []
    for a in candidate["characters"]:
        for b in old["characters"]:
            matches = [f for f in CHAR_FIELDS if similarity(a.get(f), b.get(f)) >= 0.78]
            # Shared occupation or archetype by itself is expected. A distinctive
            # personal trajectory plus several character specifics merits review.
            strong = ("life_path" in matches and len(matches) >= 4 and
                      any(f in matches for f in ("background", "distinctive_traits", "relationship")))
            if strong:
                results.append({"candidate_character": a.get("name", ""),
                                "prior_character": b.get("name", ""),
                                "matching_fields": matches})
    return results


def find_story(data, sid):
    for story in data["stories"]:
        if story["story_id"] == sid:
            return story
    raise RegistryError(f"Unknown story ID: {sid}")


def compare(candidate, data, revise=None):
    if revise:
        find_story(data, revise)
    matches = []
    checked = 0
    for story in data["stories"]:
        if story["story_id"] == revise:
            continue
        for version in story["versions"]:
            checked += 1
            old = version["candidate"]
            scores = {f: similarity(candidate.get(f), old.get(f)) for f in STORY_FIELDS}
            strong = [f for f, score in scores.items() if score >= 0.72]
            core = [f for f in CORE_FIELDS if scores[f] >= 0.72]
            chars = character_matches(candidate, old)
            reasons = []
            if scores["premise"] >= 0.9 and len(words(candidate["premise"])) >= 4:
                reasons.append("Near-identical concrete premise")
            if (len(core) >= 3 and any(f in core for f in ("kindness_act", "transformation", "payoff"))
                    and (len(strong) >= 4 or scores["premise"] >= 0.72)):
                reasons.append("Multiple central plot mechanisms overlap")
            if len(core) >= 2 and chars:
                reasons.append("Plot overlap and distinctive character reuse")
            if chars:
                reasons.append("Repeated distinctive character concept")
            if good(candidate.get("screenplay")) and similarity(candidate["screenplay"], old["screenplay"]) >= 0.92:
                reasons.append("Near-identical screenplay vocabulary")
            if digest(candidate) == version["content_hash"]:
                reasons.append("Identical full candidate")
            if reasons:
                matches.append({
                    "story_id": story["story_id"], "version": version["version"],
                    "title": old["title"], "reasons": reasons,
                    "matching_plot_fields": strong, "character_matches": chars,
                    "field_similarity": {f: round(v, 3) for f, v in scores.items() if v > 0},
                })
    return {
        "status": "similarity_flagged" if matches else "no_automated_strong_match",
        "approved_versions_checked": checked,
        "matches": matches,
        "semantic_review_required": True,
        "note": "Lexical checks do not establish conceptual originality. Agent must review all fingerprints.",
    }


def fingerprint(story, version):
    c = version["candidate"]
    return {
        "story_id": story["story_id"], "version": version["version"],
        "approved_at": version["approved_at"],
        **{field: c.get(field, "") for field in
           ("title", "story_pattern", "narrative_structure", "hook", "setting", "time_gap") + STORY_FIELDS},
        "characters": c["characters"],
    }


def run(args):
    directory, path = resolve_workspace(args.workspace)
    if args.command == "init":
        directory.mkdir(parents=True, exist_ok=True)
        with write_lock(directory):
            if path.exists():
                data = load_registry(path)
                return 0, {"status": "already_initialized", "registry": str(path),
                           "stories": len(data["stories"])}
            # A nonempty history directory with missing registry is suspicious.
            other = [p.name for p in directory.iterdir() if p.name != ".write-lock"]
            if other:
                raise RegistryError("History directory is nonempty but registry.json missing. Recover history first.")
            data = {"schema_version": SCHEMA, "created_at": now(), "stories": []}
            write_atomic(path, data)
            load_registry(path)
            return 0, {"status": "initialized", "registry": str(path), "stories": 0}
    if args.command == "list":
        data = load_registry(path)
        versions = [fingerprint(s, v) for s in data["stories"] for v in s["versions"]]
        return 0, {"registry": str(path), "stories": len(data["stories"]),
                   "approved_versions": len(versions), "fingerprints": versions}
    if args.command == "show":
        data = load_registry(path)
        return 0, find_story(data, args.story_id)
    candidate = validate_candidate(read_json(Path(args.candidate).expanduser()),
                                   complete=args.command == "approve")
    if args.command == "check":
        result = compare(candidate, load_registry(path), args.revise_story)
        return (2 if result["matches"] else 0), result
    if not good(args.approval):
        raise RegistryError("Actual explicit user approval text is mandatory.")
    if not directory.is_dir() or not path.is_file():
        raise RegistryError("Registry not initialized; do not silently create history.")
    with write_lock(directory):
        data = load_registry(path)
        result = compare(candidate, data, args.revise_story)
        if result["matches"]:
            return 2, result
        content_hash = digest(candidate)
        if args.revise_story:
            record = find_story(data, args.revise_story)
            if record["versions"][-1]["content_hash"] == content_hash:
                return 0, {"status": "already_registered", "story_id": record["story_id"],
                           "version": record["versions"][-1]["version"], "registry": str(path)}
        else:
            sid = "ST-" + uuid.uuid4().hex[:16]
            while any(s["story_id"] == sid for s in data["stories"]):
                sid = "ST-" + uuid.uuid4().hex[:16]
            record = {"story_id": sid, "created_at": now(), "versions": []}
            data["stories"].append(record)
        entry = {"version": len(record["versions"]) + 1, "approved_at": now(),
                 "approval": args.approval.strip(), "content_hash": content_hash,
                 "candidate": candidate}
        record["versions"].append(entry)
        validate_registry(data)
        write_atomic(path, data)
        verified = find_story(load_registry(path), record["story_id"])["versions"][-1]
        if verified["content_hash"] != content_hash or verified["version"] != entry["version"]:
            raise RegistryError("Registry written but verification failed; inspect before retry.")
        return 0, {"status": "registered", "story_id": record["story_id"],
                   "version": entry["version"], "registry": str(path),
                   "approved_versions_checked": result["approved_versions_checked"],
                   "approved_at": entry["approved_at"], "content_hash": content_hash}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "list", "check", "approve", "show"):
        p = sub.add_parser(name)
        p.add_argument("--workspace", required=True)
        if name in ("check", "approve"):
            p.add_argument("--candidate", required=True)
            p.add_argument("--revise-story")
        if name == "approve":
            p.add_argument("--approval", required=True)
        if name == "show":
            p.add_argument("--story-id", required=True)
    args = parser.parse_args()
    try:
        code, result = run(args)
    except (RegistryError, OSError, ValueError, TypeError) as e:
        code, result = 1, {"status": "error", "message": str(e)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
