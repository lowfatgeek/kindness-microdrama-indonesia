# Production workflow — 6 phases, 16 steps, 4 gates

Default planning workflow, scalable to agent capabilities. Work only requested scope. Ask for material decisions, apply harmless defaults transparently. Approval gates may be answered in natural language; only treat a clear affirmative referring to the actual completed deliverable as approval. For planning-only projects, clearly distinguish locked plans from ungenerated media and pending asset/video approval.

| Phase | Step | Deliverable / action |
|---|---|---|
| Development | 1 Research | Original concept inspiration, evidence level and constraints; read registry before ideation. |
| | 2 Config | Story configuration matrix selections, channel workspace and episode scope. |
| | 3 Ideation | 3–5 options by default (3–10 configurable), each distinct from history and batch; user chooses or authorizes autonomous draft selection. |
| | 4 Outline | Synopsis and timed beat sheet, curiosity loops, impact bridge. |
| | 5 Screenplay | Scene/shot-aware screenplay with natural dialogue, visible action and exact ending. |
| | 6 Critic/revision | Score, novelty check, revise, present full story for approval. Gate 1: story lock, immediately register approved version. |
| Pre-production | 7 Visual bible | Characters, environments, props, voice and visual style. |
| | 8 Storyboard | Scene/shot list with timing, continuity ledger, visual flow. |
| | 9 References | Image prompts and actual approved references if possible. Gate 2: visual lock. |
| Production | 10 Generation prompts | English model-neutral or tailored prompts, exact Indonesian speech; planned audio. |
| | 11 Generate | Actual reference/video/audio outputs if authorized, log tool and assets. |
| | 12 Shot QC | Inspect/gap-fix clips; Gate 3: assets approved. |
| Post-production | 13 Edit | Timeline, cuts/holds, music, SFX, actual subtitles, assembly. |
| | 14 Final QC | Inspect render at target aspect/duration; Gate 4: final video approved. |
| Distribution | 15 Publishing package | 3–5 title options, captions/descriptions, 3–5 relevant hashtags, cover brief/art if requested, clear AI fictional disclosure, platform specifics if verified. No publish without separate explicit authorization. |
| Learning | 16 Analytics | Record actual observations, test hypotheses, refine next stories; no invented retention/viral prediction. |

Suggested beat timing for 150s (adjust structure): hook 0–5s; setup + conflict 5–28s; kindness and immediate impact 28–57s; transition & credible progress 57–83s; new conflict/mystery 83–115s; recognition/reveal 115–133s; repayment/closure 133–150s. Not fixed: for immediate reciprocity, use more time to develop the encounter and motive rather than artificial time jumps. Plan first 1–3s to sustain viewer interest, end with earned resolution. Shorter formats sacrifice side beats, not causal logic.

## Mandatory v0.2.0 checks
Read [emotion and continuity](emotion-continuity.md) and fill assets/scene-plan.json after synopsis, before beat sheet and screenplay. Set cast IDs, emotional stakes, scene-level acting E1–E5, intense readable hook, critical prop references and transitions. Naturalize dialogue, audit emotional impact, reveal timing and cast completeness before Gate 1. Recheck continuity at storyboard and asset QC. Apply [quality rubric](quality-rubric.md). Planning outputs are provisional until relevant gates are approved.

## Layout

Workspace is channel-specific (or an explicitly designated multi-channel parent with separate channel directories). Registry is canonical for that channel; do not place per-episode registries or embed history in installed skill. Example:
```
<channel-workspace>/
  story_registry/
    registry.json
  episodes/
    <episode-slug>/
      project_status.json
      01_story/
        story_config.json
        story_ideas.md
        synopsis.md
        beat_sheet.md
        screenplay.md
        story_candidate.json
        story_quality_review.md
      02_visual_bible/
        characters.md
        environments.md
        props.md
        visual_style.md
      03_storyboard/
        storyboard.md
        shot_list.json
        continuity.md
      04_prompts/
        image_prompts.md
        video_prompts.md
        audio_prompts.md
      05_assets/
        characters/
        reference_frames/
        video_clips/
        audio/
      06_post_production/
        editing_plan.md
        subtitles.srt
        quality_check.md
        final_video.mp4
      07_publishing/
        youtube.md
        facebook.md
        cover.png
      08_analytics/
        performance.json
        retrospective.md
```

Create only artifacts actually used at the requested stage. Copy templates from the skill assets. Fill full candidate JSON with exact synopsis/beat sheet/screenplay text before approval, not just file paths or short summaries. State narration and dialogue separately in screenplay; scene headers include time/place, action in present tense, speaker, dialogue, cues and estimated duration. Beat sheet and shot list include elapsed timings and function, review duration arithmetic.

Persist stage/gate status and evidence in project_status.json. If a locked story is changed, reopen Gate 1, register approved version under same ID, mark affected downstream gates stale; do not silently overwrite approved story or continue with stale references. If only a visual/publishing detail changes, update affected later gates without rewriting approved story. If user returns after a break, show current status and next decision; do not require reapproval solely for session changes.

## Modes

Manual: present configuration/ideas and user selects. Semi-auto: choose defaults and propose strongest idea; user approves completed story and later gates. Autonomous draft: create a full unapproved screenplay/plan; stop at Gate 1 if no explicit story approval. Planning-only: prepare documents/prompts at approved scope; if user requests provisional later stages before approval, label as drafts, not locked; do not claim production or approval. Full production: use available tools with explicit scope, budget and consent, follow gates, inspect actual media. Research-only: do not create duplicate story records from reference analyses.

## Analytics

Collect actual platform, publication date, observation date, video duration, views, watch time/average view duration, completion or retention curve, likes/comments/shares/saves/subscriber changes, as available, plus sample size and definition. Missing fields stay null/unknown. Compare similar duration, platform and audience window. Track hook type, story pattern, time gap, character pairing and payoff; suggest one testable change per experiment rather than copying the top performer. Keep approved registry even for unpublished or unsuccessful stories; avoid deletion to artificially reset originality.

Use [Storyboard-First with Adaptive Reference Selection](hybrid.md) for steps 8–12. Record level, route, separate storyboard and video inputs, and exclusions per generation in assets/generation.json.
