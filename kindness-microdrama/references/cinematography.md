# Cinematography, AI generation and post-production

## Visual design

Default: 9:16 vertical, 1080×1920 delivery, cinematic photorealistic Indonesian everyday environments. Use realistic clothing, architecture, transport, currency and props consistently; avoid generalized "Asian" visual shorthand. Natural grounded lighting, readable silhouettes and restrained grading. Vary settings and visual tone to fit each story. Use realistic local casting and avoid celebrity likenesses. Keep essential faces, hands, objects and captions away from interface edges; check preview on actual device/platform as feasible.

## Visual bible before shot generation

- Character ID per individual (not a new ID per age): name, age by timeline, gender/presentation if relevant, appearance, face/hair/skin, height/build, outfit and wear, distinctive consistent details, posture and personality, expressions, voice/accent, front/profile/three-quarter/full-body reference needs, age progression. Use consented/reference assets only. Lock identity and proportions, changes only when story requires.
- Location ID: layout, geography, practical light, time/weather, interior/exterior, spatial anchors, entrances, reference angles. Avoid random geography changes between shots.
- Prop ID: size, material, color, marks, position, owner, condition and evolution. Reference key objects or motifs, not every incidental item.
- Style bible: lens feel, exposure, color palette, grain, aspect, level of realism, camera movement, emotional pacing, voice/sound design. Keep visual style consistent, not monotonous.
- Continuity ledger: timeline/age, wardrobe, object ownership/condition, hand positions, blocking, screen direction and look direction, light/weather, action in/out. Use concrete continuity facts in each reference and video prompt.

## Shot library (SZ)

SZ-01 Extreme Wide Shot; 02 Wide Shot; 03 Medium Shot; 04 Medium Close-Up; 05 Close-Up; 06 Extreme Close-Up; 07 Two Shot; 08 Over-The-Shoulder; 09 POV; 10 Insert; 11 Reaction; 12 Cutaway. The latter categories describe coverage and may use different shot sizes. Choose by information needed: context, interpersonal space, visible action, emotion, motif, or transition. Eye-level default; high/low, top-down, profile and three-quarter where motivated. Avoid sensational angles or making a character visually weak merely because they receive help.

## Camera movement (CM)

CM-01 Static (roughly half of shots as a starting default); 02 Slow Push-In; 03 Pull-Out; 04 Pan; 05 Tilt; 06 Tracking; 07 Subtle Handheld; 08 Reveal Movement. One motivated movement per short clip; do not stack needless instructions. Static close-ups and holds can land emotion better than incessant zooming. Keep human motion and camera motion feasible for the generator.

## Shot function (SH)

SH-01 Establishing; 02 Intro; 03 Hook; 04 Conflict; 05 Vulnerability; 06 Decision; 07 Kindness; 08 Reaction; 09 Motif Insert; 10 Suspense; 11 Transition; 12 Montage; 13 Recognition; 14 Reveal; 15 Payoff; 16 Closing. Assign primary function and check no repeated beat wastes runtime.

## Storyboard and editing grammar

- A scene is a narrative/location/time unit; a shot is a camera view with a function; a generation clip is an actual model output, which may contain all or part of a shot. Do not assume one scene = one 5s clip. Default ~20–35 shots for 150s but adapt to actual content/clip limits. Timing must add up.
- Use shot/reverse shot and 180-degree axis/eyelines; action then reaction; reaction before reveal when appropriate; insert/cutaway; motivated hard cuts; match cut for callbacks and time changes; montage or ellipsis for credible transformation; parallel editing with timeline clarity; J/L cuts with audio; hold after payoff. Do not overuse crossfades.
- Key story time jump must be legible: costume/age/location changes, visual match, practical context, or editor-added time card. Do not invent extra dialogue to explain every transition.
- Direct a believable performance: observable micro-gestures, tiny pauses, subtle tension, eye movements, object interaction. Emotional payoff can use a static hold and restrained music.
- Each storyboard entry: scene/shot IDs, timeline, exact duration, function, reference IDs, framing/angle/camera movement, beginning action→ending action, characters/props/location, dialogue/speaker, audio, preceding/following continuity, transition, production risk. Adjust actual shot durations after rendering. Use assets/shot-list.json shape.

## Prompt construction

Each image reference prompt in English specifies reference IDs and visual facts in prose (do not assume models understand custom IDs without attached references), Indonesian location, character continuity, wardrobe, props, composition/framing, lens feel, natural lighting, realism, 9:16, no contradictory directions. Keep reference identity consistent across generations. Name output files with stable IDs.

Each video prompt in English is self-contained: starting reference(s), duration supported by chosen model, scene and continuity, ordered visible actions, camera position/movement, performance and precise time budget, authentic ambient sounds, exact Indonesian dialogue plus speaker, no extra speech if silent, end frame/action needed by edit. Include negative constraints only where supported. Use short feasible motions; break complicated physical interaction into coverage or cuts. Do not use instructions that simultaneously contradict movement/framing/time. Verify model features/clip limits when actual tools chosen. If not known, state assumptions and give a model-neutral prompt.

Template, not a story:
- Shot ID / planned duration / generation model if known
- Reference input(s): actual file and visual continuity
- English visual prompt: setting, character appearance/actions, framing and movement, lighting/continuity, ending action
- Dialogue in Indonesian, exact locked line (or no dialogue), speaker/voice direction
- Ambient audio / sound effects; music separately in editing if useful
- Generator constraints / potential failure / alternate coverage

Keep subtitles, logos and essential text for edit unless verified renderer is reliable. Do not put copyrighted music in generation prompts. Avoid unnecessary multi-speaker lip sync; separate voice recording can be preferable.

## Asset QC and final edit

Inspect actual media, not only prompts. Check facial identity and age progression, outfit/props/setting, anatomy and hand interactions, motion artifacts, screen direction/eye-line, frame readability, audio clipping/no unintended speech, lips/speaker/timing, continuity. Replace faulty clips or plan a sensible cutaway, not a knowingly contradictory edit. Keep file statuses: planned/generated/verified/approved/needs revision. For render, check audio balance (speech intelligible; music low beneath dialogue), intentional silence, ambience match, cuts, subtitle sync and legibility, total duration, vertical safe area, color consistency, disclosure text/caption, licensed audio. Watch at normal speed and spot-check silent/mobile preview. Report any residual flaws. Export video where supported; never claim to have generated or inspected absent media.
