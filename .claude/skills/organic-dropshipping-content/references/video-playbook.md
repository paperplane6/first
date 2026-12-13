# Video playbook: viral structure, beat sheets, realism

## Strategy
- **Niche:** start broad ("ordinary places") and let the comments reveal the buying niche. Avoid audiences that police the product in the comments (safety and "not allowed" backlash kills a video).
- **Differentiate:** find the setting, ICP or hook no competitor runs. Don't copy the saturated angle.
- **Test properly:** 3–5 hook concepts × a couple of B-roll/angle variations. The body stays the same so hooks can be split-tested. Don't drop a product too early.
- **Benchmark against the BEST competitor video,** not the average. List exactly what makes it better (camera, pacing, acting, realism) before scripting.

## What made competitors go viral (teardown patterns)
- **Proof first:** show how it works before anyone asks (purse: plug the cable into the iPhone in the first shot). 57K likes vs 5K for the same account's gimmick-only video.
- **Capacity/objection shot:** a water bottle and lip gloss go into the purse, so "it's a real purse".
- **One person, one continuous mini story:** get ready → leave → payoff in public.
- **Permission/identity language:** "Normalize answering your purse in public". "Book lovers x [store] 😳📚" with a spoken "Stop, no way!".
- **Pet/family reactions** (cat socks: the cat confused by the "paw" socks), with a high comment-to-like ratio and the CTA "Comment 'Socks'…".
- **Fake-store reveal then flip:** "JK, we make them 🤭".

## Sequence (every non-swap video)
Relatable pain/hook → product enters with a physical action → product in use → real people react → payoff/transformation → settled final shot.
- **Hook (0–3s):** one relatable text line held for the whole video. The first frame is a candid human moment with a face and an emotion, never product-only. Add a scroll-stopping physical event where it fits.
- **Pacing:** ~15s, 5–7 cuts, ~1.5–3s per shot, cut on motion, and every cut moves the story forward. With two product variants in one video, trim each body clip to ~2.5–3s.
- **Product showcase:** once it appears it's in every shot, shown whole at least once with clear scale on a human body, used naturally, never presented to camera like an ad.
- **Ending:** a payoff shot, no hard sell. The CTA lives in the caption: "Comment '<keyword>' for the link".
- **Sound:** natural ambient sound of the setting, no music unless asked (the user adds music in-app).
- **Voice line:** the person filming calls the subject by name ("Hey Tyler, they're laughing at you"). It comes after the visible reaction. If it's missing, add it for free with `add_voice_line.sh`.

## Master beat sheet first (lesson from a scrapped video)
Before any video prompt, write the whole 12–15s video as ONE second-by-second timeline (every person, action, camera move, sound and text overlay), then cut it into clips. Show it to the user before generating.

What broke the scrapped "Black Friday" video:
1. **Cause and effect out of order.** Onlookers laughed before she did anything. Reactions come AFTER the cause, with a believable delay: notice → glance → double-take → small reaction.
2. **Beats didn't line up across clips.** Each clip must start exactly where the previous one actually ended (use its real last frame), and the prompt must state the exact starting pose.
3. **Too many motions in one 4s clip**, which caused bad poses. One big body movement per 4s clip max.
4. **No flow.** It read as three separate generations. Consider one continuous Seedance take for hero moments (quote it first, since it costs more).

What made the "barber" video work: one stationary main action (cutting) that keeps everyone moving naturally, steady indoor light, one clear job per clip, and background people with their own continuous task.

## Reactions
- Human-sized: a glance, a small smirk, a quiet laugh, a nudge to a friend, then back to what they were doing. Never "overly gassed": no big gasps, no doubled-over laughing, no pointing and staring for the whole clip. Write "subtle, realistic, human" into every reaction.
- **Onlookers live their own moment until the reaction beat** (fishing, cutting hair, sipping coffee, scrolling). Write each person's timeline into the prompt (0–1s, 1–3s, 3–4s).

## Talking to camera (3-2-1 reveals, selfie hooks)
- The head faces the lens with eyes on the camera, small natural nods with the words, and quick glances down at the product. Never a held head tilt or posed angle.
- Energy "excited but real": genuine smile, eyebrows up, a little shoulder bounce, busy hands, like sending a video to your best friend. Never exaggerated.
- **The start frame is only the first instant.** Within ~0.5s the person is already moving (settling, straightening, breathing).
- Reveal timing: the cloth stays on during the count and is pulled only on the last line ("3, 2, 1… let's see how it turns out!").

## Realism standard (write it into every prompt)
- **Text-safe framing:** keep the top ~25% clear (for the text hook) and the bottom ~20% clear (captions and app buttons). The face sits mid-frame, with eyes about 40–50% down, centered. Standard line: "subject's face centered in the middle of the frame, generous empty headroom above her head for text, nothing important in the top quarter or bottom fifth".
- Shot on iPhone, handheld, gentle natural drift, eye level or real POV. Organic UGC, never cinematic: no gimbal glides or dramatic angles.
- **No background blur or bokeh. No grain, noise or compression softness.** Everything sharp, clean and smooth.
- **Vary the camera across a video** like a friend filming (side or behind for the walk-in, three-quarter front for the action and payoff, closer for reactions). Subjects look at what they're doing, not the lens, unless it's a deliberate look-to-camera beat.
- **Organic movement, never frozen poses.** Walking means facing where you're going, then turning to act. Nobody holds the start-frame expression.
- **People:** 3D skin with depth and texture (never plastic or airbrushed), eye catchlights, realistic hands and knuckles, real fabric texture, natural anatomy and balance, relaxed stance, natural walk. Attractive-but-normal and relatable.
- **Light comes from the setting:** sunlight outdoors; indoors, window daylight plus the room's own lamps. Never ring lights or studio light.
- **"No text"** means no captions or overlays. Text that belongs to real objects (packaging, the logo on the box) stays.
- **Home/UGC look:** phone-filmed, imperfect, real clutter, a real reader's or owner's space. Never styled, rainbow-sorted or cinematic.

## Shot logic
- Before each clip, check where things are, which way people face and walk, what happens next, and whether it fits the real setting.
- A start frame is the natural opening moment. But compare to the competitor first: if their proven format is seated with the product on the table, don't default to "walking in".
- Camera follows the action (the person walks toward us → the camera backs up). Reactions face the action.
- Moving vehicles need real forward motion: wheels spinning, background streaming, the camera car pacing alongside.
