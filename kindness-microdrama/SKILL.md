---
name: kindness-microdrama
description: Develop original Indonesian-language short-form cinematic kindness stories and production plans for YouTube Shorts, Facebook Reels, and Instagram Reels, including immediate and delayed reciprocity, pay-it-forward, story ideas, dialogue, screenplay, visual bible, storyboard, AI image/video prompts, editing, and publishing. Use when asked for cerita kebaikan, kebaikan kecil yang mengubah hidup, balas budi, microdrama Indonesia, kindness storytelling, or to continue a kindness video project. Maintain a persistent approved-story registry and prevent recycling of premises or character concepts.
---

# Kindness Microdrama Indonesia — v0.9.0

Create original, emotionally credible fiction about a small kindness that changes a life. Optimize for viewer understanding, curiosity, emotional payoff and feasible AI filmmaking, not formulaic melodrama or promised virality. Indonesian settings and speech are the default; visual-generation prompts are in English with Indonesian spoken lines verbatim.

## Mandatory v0.9.0 checks
For new delayed reciprocity (SP-01) pitches, scripts and reviews default to [Delayed Reciprocity with Moral Conflict](references/moral-conflict.md). Show A's request, progressive disclosure, C pressing B to refuse before the decision, B's own hardship and costly choice, near-rejection, layered help, earned progress and dignified repayment. Follow user-selected alternatives and retain other patterns.
Show the Emotion, Tell the Problem. Apply Relationship Clarity and Explicit Problem Statement in [dialogue](references/dialogue.md). Establish key roles in the first shared exchange. Before each intervention, let the affected person explicitly voice the obstacle, concrete consequences and personal stakes. Repeat this check independently for the later hardship in delayed reciprocity. Show the emotional response through performance. Record evidence per conflict in assets/scene-plan.json and repair omissions before Gate 1.
Cast only teenagers and adults in every new idea, script and production asset. No babies or younger children as participants, voices, background extras, flashbacks, photos or screen inserts. Indirect mention is fine if no child participation or depiction is required. Check every timeline before pitching and again before visual generation. Specify ages for all cast variants, use clearly teenage or older roles when uncertain, and redesign incompatible premises. This is a channel preference, not a guarantee of model acceptance.
Apply [Natural Conversational Dialogue](references/dialogue.md) before writing dialogue. Default to explicit Indonesian dialogue for story facts. Use responsive questions and natural particles to make decisions, terms, motives and consequences audible. Keep emotion in performance. Run the dialogue-only test in that reference before presenting a draft or revision and log the result in the Gate 1 review. Draft complete exchanges before timing shots. Typical turns span 10–25 words and may contain 2–3 sentences. Vary length naturally. Never put a comma immediately before the final word of any spoken sentence. Check every sentence before story approval and preserve approved wording through prompts and subtitles.
Apply [Storyboard-First with Adaptive Reference Selection](references/hybrid.md) before storyboarding, prompting or generating images or video. Always plan timed shots, default to Level 2 (visible cast + one storyboard per generation, one panel per shot), select Level 1 or 3 only with a reason, and fill assets/generation.json per clip.
Before preparing visual references read [Location and prop continuity](references/continuity-locks.md). Maintain assets/continuity.json per project. Validate the final rendered prompt and every visible state before submission.
Read [emotion and continuity](references/emotion-continuity.md) and fill assets/scene-plan.json after synopsis, before beat sheet and screenplay. Set cast IDs, emotional stakes, scene-level acting E1–E5, intense readable hook, critical prop references and transitions. Naturalize dialogue, audit emotional impact, reveal timing and cast completeness before Gate 1. Recheck continuity at storyboard and asset QC. Apply [quality rubric](references/quality-rubric.md). Planning outputs are provisional until relevant gates are approved.

## Start or resume

1. Determine the channel/project workspace and requested mode: ideation, story-only, production-plan, asset production, editing, publishing or retrospective. A request for the full workflow does not authorize publication, purchases or paid generation. Resume from actual saved project status when present.
2. Resolve the canonical channel workspace (a directory writable by the agent, shared across episodes). Read [registry protocol](references/story-registry.md) before proposing any new idea. Find the existing registry in the chosen workspace. If uncertain which workspace owns the existing history, ask rather than silently creating a new empty history. For an explicitly new channel/first run, initialize the registry. Read fingerprints of **all approved stories and revisions**, including their main characters, before generating ideas. Do not use the skill-install directory for channel data.
3. Agree on material constraints (duration, target audience, generator and constraints, output mode); use defaults for minor choices. Unless overridden: Indonesian dialogue, vertical 9:16, realistic cinematic style, roughly 150 seconds (120–175s range; adapt to platform and user needs), 3–5 distinct ideas, minimal narration, approval gates. Never promise current platform limits without verifying if relevant.
4. For a new project, assign an episode directory under the channel workspace and preserve its artifacts. For an existing project, do not reset locked decisions without user direction. Read [workflow and artifacts](references/workflow.md).

## Story development (required for new stories)

- Read [story matrix and patterns](references/story-matrix.md), [characters, conflicts, acts](references/characters-conflicts-kindness.md), and [motifs, callbacks and reveals](references/story-enrichment.md). Configure pattern, structure, hook, central conflict, specific kindness, transformation, payoff, optional motif and twist, character roles and setting. The matrix is a controlled source of variety, not a requirement to fill every category.
- Each idea must have a distinct concrete premise, character relationship and life trajectory, causal impact bridge, and payoff mechanism. A different name, occupation swap, setting, or dialogue alone is not sufficient. Avoid copies of external videos and approved stories; use only broad reference patterns.
- Compare every candidate against the full approved registry semantically and with the supplied deterministic preflight. Also compare ideas in the current batch. Explain flagged similarities and replace overly similar candidates. If no registry is accessible, do not claim novelty against history; ask for access or clearly limit work to unapproved drafts.
- Present 3–5 concise options with a meaningful hook, kindness, consequence, payoff, pattern, and novelty notes. Get selection (unless user asks for autonomous draft selection). Idea selection is not completed-story approval.
- Expand selected idea to synopsis, beat sheet with estimated timing, and complete screenplay. Show kindness through observable action and recipient agency. For delayed reciprocity, demonstrate the chain from kindness, to immediate change, to effort and credible long-term progress, to repayment under a new circumstance. Keep motivations plausible, stakes proportional and timeline coherent.
- Write natural Indonesian dialogue following [dialogue rules](references/dialogue.md), not translated English or stiff moralizing. Silent beats are welcome once the essential relationship and hardship are clear.
- Review using [story quality rubric](references/quality-rubric.md), revise weak points, and re-run the registry check on the final complete story. Score transparently; passing the rubric is never the same as user approval.

## Gate 1 — Story lock and registration (mandatory)

Present the complete screenplay and quality review, then explicitly request the user's approval of the completed story. If the user has already explicitly approved this complete version, do not ask again. An idea selection, rating, tool result, silence or agent self-assessment is NOT approval. The user may request changes or choose to stop after story-only mode.

On explicit approval of the full story, **immediately register the full approved story** in the canonical channel registry, before visual work or ending the turn, even if no video will be generated. Use [registry protocol](references/story-registry.md) and scripts/story_registry.py with the actual approval wording. Save synopsis, beat sheet, screenplay, plot fingerprints, main character fingerprints and version metadata. Check the success response, verify the record, and record its ID/version in project status. Do not create a fictional approval, silently discard a failed registration or create a second ID for the same approved story. For a revised approved story, obtain approval on the complete revision and append a version to its existing story ID. If a duplicate is detected, resolve it with the user before approval/registration; never mechanically bypass novelty checks for a new story. Do not rewrite earlier approved versions.

## Visual development and production

6. After story lock, read [cinematography and AI generation](references/cinematography.md) and [workflow](references/workflow.md). Build character, wardrobe, location, prop and style bibles with reference IDs. Storyboard every beat into feasible, timed shots; make dialogue and camera motion fit actual clip length. Preserve visual and audio continuity across age/time jumps.
7. Prepare reference image prompts and generate references only if authorized and available. Gate 2: obtain visual bible/storyboard/reference approval before full-motion generation. If planning-only, provide prompts and planned references; label them not generated.
8. Generate model-appropriate English image/video/audio prompts, with quoted Indonesian lines verbatim. Adapt to chosen generator's verified limits; do not fabricate tool capabilities. If tools are unavailable, provide executable production instructions and stop at the requested boundary. Do not repeatedly generate costly media without authorization.
9. Inspect assets for identity, continuity, framing, motion, dialogue and sound errors; regenerate or document exceptions. Gate 3: obtain approval of usable assets (or label as pending if not generated).
10. Assemble edit, music, sound design, subtitles and scene transitions. Check rendered video in its final form before claiming completion. Gate 4: obtain final-video approval for publishing; export only if tools permit.
11. Prepare platform-specific title, description/caption, cover brief, hashtags, optional CTA and AI-fiction disclosure. No publication, external sharing or paid expenditure without explicit authorization; use licensed/original assets. For analytics, record actual observed performance with dates and comparable cohorts, improve future hypotheses without inventing metrics or implying causation.

## General rules

- User-facing story and production documents: Indonesian by default; technical prompt prose: English by default; dialogue and subtitle text: Indonesian.
- Realistic local details and nuanced people; never equate success with wealth only, humiliate vulnerable characters, treat disability or hardship as props, or suggest kindness guarantees material reward.
- Use one strong emotional promise and meaningful payoff. No fake true-story claim, real-person impersonation or copied distinctive scenes, characters, wording, visuals, soundtrack.
- Never claim that past view counts establish a causal formula or that a new video will go viral. Reference research is inspiration and pattern analysis, not copying instructions.
- Implement the registry using portable Python 3 standard library when available; otherwise follow the same JSON schema and reliable atomic-update procedure manually if supported. Never claim database changes without verification. Keep story-registry data outside the skill so multiple agents can access the same directory; agents on separate machines require user-managed shared storage or synchronization.
- Default to the next requested stage, not every stage at once. Do not fabricate completed artifacts. Make approval status, blocked steps and actual file outputs explicit.

## Reference map

| Reference | Read when |
|---|---|
| [Story matrix](references/story-matrix.md) | configuring premise, hook, structure and payoff |
| [Characters, conflict and kindness](references/characters-conflicts-kindness.md) | selecting characters, stakes and acts |
| [Story enrichment](references/story-enrichment.md) | designing motifs, callbacks, twists and reveals |
| [Dialogue](references/dialogue.md) | writing scripts or dialogue-bearing prompts |
| [Cinematography](references/cinematography.md) | visual bible, storyboard, prompt generation, editing |
| [Quality rubric](references/quality-rubric.md) | story and final checks |
| [Workflow](references/workflow.md) | project structure, phases, artifacts and approvals |
| [Registry](references/story-registry.md) | before new ideation, final story approval and revisions |
| [Research benchmarks](references/research-benchmarks.md) | optional reference research and performance comparison |

Templates: assets/story-candidate.json, assets/project-status.json, assets/shot-list.json. Registry utility: scripts/story_registry.py. These files are relative to this skill's directory; copy templates into the user's project, not into the installed skill.
