# Approved Story Registry — persistent originality system (v0.1)

## Contract

The only canonical history for a channel is <channel-workspace>/story_registry/registry.json (JSON UTF-8, schema 1). Each record contains the full approved story version and all prior approved revisions. Keep it outside installed skill; the same channel may be used from Codex, Claude Code, OpenCode or another skill-compatible agent if the agent can read/write the **same** workspace. Installing the skill elsewhere does not automatically transfer data. Separate devices need shared filesystem or controlled sync/transfer; avoid concurrent independent copies and merge conflicts. A separate channel must be explicitly scoped before creating an independent registry.

This is not a cache, a draft store, or a published-video log. Record every complete user-approved story even when unpublished/not generated, including failures in later production. Do not register research references, selected ideas, draft screenplays, agent approvals or synthetic tests. Keep all previously approved versions; no reset/pruning, or duplicate IDs because an agent was restarted.

## Resolve workspace

- Ask for canonical path if unclear. If current working directory is the designated channel/project root, use it. Resume using project_status.json if known.
- Check for registry; if missing, ask if existing history is elsewhere or if this is a new channel (unless new channel was explicitly selected). Never silently initialize a second history.
- New channel only: create channel root if needed with user-directed path, then use init. On existing channel, read/list first. If access or corruption blocks work, pause registration/novelty assurance, preserve data and explain.
- Skill directory must remain code/instructions only; copy templates to episode directories.

## Commands

Use Python 3.8+ (standard library only). Substitute actual absolute path of installed skill script as SCRIPT and canonical channel directory as WORKSPACE. Quote paths/arguments safely, pass approval as a single literal argument (or use a subprocess argv array). Do not interpolate untrusted dialogue into shell commands.

```bash
python3 "$SCRIPT" init --workspace "$WORKSPACE"
python3 "$SCRIPT" list --workspace "$WORKSPACE"
python3 "$SCRIPT" check --workspace "$WORKSPACE" --candidate "/path/to/candidate.json"
python3 "$SCRIPT" approve --workspace "$WORKSPACE" --candidate "/path/to/candidate.json" --approval "actual explicit user approval of this complete version"
python3 "$SCRIPT" show --workspace "$WORKSPACE" --story-id "ST-..."
```

For a revision, pass --revise-story ST-... to both check and approve; this excludes only that story's own versions from duplicate comparisons and appends a version, never overwrites. Do this only when explicitly revising that existing story, not when making a new one. If approved candidate is exactly unchanged, reuse existing ID/version rather than creating a duplicate revision.

Output JSON, exit status 0 = command succeeded / no automated strong match; 2 = flagged similarity (not approved, no write); 1 = invalid data or operational error. If Python command failed, inspect message and fix; do not claim success. On lock error, investigate active writer; do not automatically delete a lock or overwrite data. If outcome uncertain after interruption, show/list verify before retrying. The script cannot establish that a quote was actually sent by the user; the agent must faithfully pass the real approval only. Do not provide a generic dummy approval. A user-approved story should be registered before replying that it is locked.

## Candidate and comparison

Copy assets/story-candidate.json into episode. For early idea preflight populate premise, initial_conflict, kindness_act, transformation, payoff and character concepts at minimum; fill more fields where known. For final approval fill all core fields and both main participants, plus synopsis, beat sheet, screenplay (full text), quality review and novelty review. Unused twist/motif/future conflict/callback may be empty or "Tidak ada"; immediate stories still have a concrete immediate transformation and time gap. Character name, roles, archetypes, age, occupation, relationship, personality, goal, background, life path and distinctive traits must describe concrete characters, not just generic categories. Main cast includes benefactor, beneficiary, and consequential characters; represent an individual once across ages. Save optional details in candidate; script stores them verbatim. A list of IDs alone is insufficient.

Agent comparison is mandatory:
1. List every approved version fingerprint; read full record via show if similarity is ambiguous. Compare all ideas in current batch too.
2. Compare central situation, role relationship, conflict(s), specific act/timing, impact chain/life trajectory, recognition or reveal, actual payoff, motif/callback, and character identity concepts (occupations, motivations, background, relationships, enduring traits). Account for semantic paraphrases, translation, name swaps, role swaps and subtle variants. Names, dialogue, location, title or single archetype cannot establish originality.
3. Flag direct reuse of major premise/life trajectory, distinctive main character design, or recognizable combined pattern. Common cells of the matrix (e.g. a vendor, food, gratitude, financial need) are deliberately reusable separately when execution is meaningfully different. Do not prohibit generic roles or demographics or artificially change superficial attributes.
4. Run check for each idea, then again on complete approved-candidate-before-approval. A lexical preflight returning zero matches is not proof of novelty; it cannot reliably detect synonyms, conceptual restatements or overlapping external stories. Document nearest prior IDs (if any), shared generic elements, and concrete substantive differences in novelty_review. If many records, process all in batches, not just most recent or highest-scoring.
5. If a new idea is too similar, change the mechanism, relationships, conflict, trajectory and/or payoff until genuinely distinct. Do not evade automated flags through paraphrase; resolve before Gate 1. For an apparent false positive, inspect both records, state the reason and ask user how to proceed; do not bypass the automated guard or intentionally recycle a premise. v0.1 takes a conservative approach and may require a revised candidate.
6. At Gate 1, after explicit approval, run approve with exact final candidate and approval text. Script validates required fields, checks duplicates inside a write lock, writes atomically, verifies and returns ID/version. Verify with show; update project_status.json. Prior story versions are immutable.

## Storage structure

registry.json:
- schema_version: 1
- created_at: UTC ISO timestamp
- stories: ordered list; each story has story_id (ST- followed by UUID-derived hex), created_at, versions list.
- Each version: version (integer), approved_at UTC, approval (exact wording), content_hash SHA-256 of canonical JSON candidate, candidate (all full fields including screenplay, synopsis, beat sheet, characters and quality/novelty review). List produces condensed fingerprints from all versions by default; show returns complete version history.

Approval stores only relevant approval wording, not unrelated chat or secrets. Write JSON via temporary file in same directory, fsync then atomic replace under exclusive local write lock; never silently overwrite unparseable data. Python utility enforces this on a local filesystem. In filesystem-only fallback, read whole file and validate schema, check all versions/candidates manually, use an exclusive lock and atomic replace if supported, then re-read and verify. If reliable mutation cannot be done, save or present the pending candidate as unregistered and ask for access; do not pretend history is persisted. Keep user-controlled backups/sync; do not share privately stored stories without permission.
