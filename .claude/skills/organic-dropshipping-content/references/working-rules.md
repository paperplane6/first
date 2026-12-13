# Working rules: how to work with the user

Each rule exists because breaking it cost credits or trust.

## Credits and approvals
- **Price first.** Give the exact credit cost and get a go-ahead before any generation, upscale or paid edit. If the message already says "go ahead" or "run it", state the price and run it in the same turn.
- **A go covers ONLY the exact items approved.** Never add end frames, glow stills, extra stills, push-ins or follow-up videos on your own. List them with prices and wait. *(Real mistake: on one product, Claude generated an end frame, a high-quality glow still, a box push-in clip and a second glow without a go. The user was upset about the wasted credits.)*
- **Cheap tier for simple stills:** GPT Image medium at 1 credit for glow and switch-on states and small fixes. Use high (2.75) only for hero frames, unless the user says otherwise.
- **Upscales cost credits too.** Topaz video 1080p for an 8s clip cost 5 credits, and the tool can't preflight the cost. Say "about 5 credits for ~8s" and check the balance before and after.
- **One render per request.** Video count = 1; images = one per shot.
- **End-frame approval gates the video.** Generate the end frame → show it → STOP. Run the video only after the user approves that exact frame, even if they already said go on the clip. *(Real mistake: a patch clip ran straight after its end frame was made, so a wrong box went into the video before the user saw it.)*
- **When the user says "leave it", leave it.** Don't re-offer paid fixes for something they've closed.

## Quizzing
- **Quiz before you generate** when anything is missing, ambiguous or illogical. Always use tap-to-answer multiple choice (2–4 options, recommended first), never a text list of questions.
- **Ambiguous references:** "it", "that one", "the other one", "the two edits". If more than one item fits, ask, naming each candidate clip or file. This applies even to free edits. *(Real mistake: "upscale it, it looks grainy, the other one doesn't" meant avatar 1's clip, but Claude upscaled the blonde one. Claude also guessed which "two edits" were meant.)*
- **Don't re-ask** anything already approved or answered in the session.
- **Work out which upload is which** (product vs person reference) from upload order and context. Don't ask the user to identify files.
- **Sometimes the user only wants the prompt.** If they describe an action, don't assume it's a generate request.

## Approvals and status
- Only the user approves. Claude writes "my notes" (problems spotted) and keeps the status at **awaiting your review**.
- Never stitch, build on or redo based on Claude's own judgment. *(Real mistake: Claude marked clips "passed" and stitched full videos on its own.)*
- **Don't scrap clips over minor details.** Redo only for broken product geometry, the wrong action, frozen people or morphing. Small flaws go in notes.

## Delivery
- Show the Higgsfield generating widget/card as soon as a job starts, and deliver results in the card, never as raw links.
- As soon as a clip finishes: download it to `clips/`, send it as a file, log it, then commit and push. Don't wait for the batch.
- Stitch every concept into ONE finished video and send it. Separate clips get sent too, but the full video is the main deliverable.
- For anything long-running, schedule a check-in instead of polling. When it fires, do only what was pre-approved; never start new generations from a check-in.
- Report honestly: if a fix didn't work, say so plainly with what's still wrong.

## Communication style the user responds to
- Short, plain answers: what was done, what it cost, what's waiting on them.
- One clear question at the end, with the price.
- Don't recap everything. Don't over-explain.

## Newer rules (Dec 2026), all from real mistakes
- **First clip of each setting first.** For every new setting, generate only its first clip and wait for approval. Then build the rest of that setting from the approved first clip so the room, outfit, product and light match. First clips of different settings may run side by side.
- **Never batch clips of one sequence.** Clips that continue the same camera angle run one at a time, each starting from the previous clip's real last frame. *(12 clips batched at once gave a different man in one clip and the woman's painted nails on his hands.)* **Exception:** once a setting's first clip is approved, clips from a DIFFERENT camera angle (close-up, payoff from another side) can be built from that clip's references and run together.
- **Copy the reference, don't reinvent it.** Every proposed clip names the competitor (or the user's own winning reel) time code it copies. If the reference jump-cuts past a hard transformation, jump-cut too.
- **Product / product-state reference images use HIGH quality** and copy the competitor's frame of that detail exactly. Never the 1-credit medium pass for these.
- **Single finished clips:** send ONE full-quality file. **Stitched videos** (drafts, FULL, LAUNCH_ALL): send the full file plus a `_phone` copy in the same turn they're built.
- **No slow motion, ever** (unless asked). Write "real-time speed, no slow motion" into every video prompt.
- **Dialogue:** default to Wan 3.0 (cheaper, can talk) or Seedance. Never script dialogue into Kling. In a non-English market, write the exact line in that language in quotes plus "speaks <language> only, no English words". Wan otherwise drifts into English, even on silent clips.
- **Don't QA results unless asked.** Deliver and stop; the user reviews. When asked to check: full size, frame by frame, side by side with the competitor frame, against the error log.
- **Never describe the camera as an object in the scene** ("iPhone lying on the rug" draws a phone in the shot).
- **Licensed characters never go in** (TV characters, cartoon brands). Use original designs, even if a competitor uses licensed ones.
- **Product selection scorecard before any credits** (`product-selection.md`): views × $/M ≥ ~$100k in OUR market, win model, timing, entry angle, conversion blockers. The user decides.
- **Launch delivery = ONE video with every approved clip** (`<PRODUCT>_LAUNCH_ALL.mp4`, untrimmed, no text) when the user wants everything together. They cut it in CapCut.
- **Saved concepts are reused by name** (`saved-concepts.md`). When the user names one, build from the template without re-quizzing the beats.
- **Cheapest model that can do the motion:** Wan for one-motion and faceless POV clips, MAGI for precise hand/product handling (unboxings), Seedance for acting, reactions and liquid/physics hooks.
