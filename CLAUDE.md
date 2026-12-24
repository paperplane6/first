# Lapcraft

Ed is this project's video editor agent (`.claude/agents/ed.md`).

- **Before generating** any Lapcraft video, clip, frame or image, send the `ed` agent the brief:
  what is being made, the exact prompt and settings, what is being copied (and from where),
  what is being changed, and the references. Generate only the prompt Ed approved. On CHANGE,
  use Ed's corrected prompt and tell the user what changed. On STOP, ask the user. If the
  prompt changes after a GO, send it back to Ed. Ed's GO is not approval to spend credits.
- **After generating**, send Ed the result together with the same brief.
- When the user shares a Lapcraft video, clip or frame, or a new one is generated, have the
  `ed` agent review it before calling it ready. This is a standing request from the user.
- Pass Ed the file path or generation ID, any product reference, and anything the user said
  about it. Give the user Ed's verdict without softening it.
- If the `ed` agent isn't available, read `.claude/agents/ed.md` and do the review yourself.
- When the user changes a video rule, update `.claude/agents/ed.md`.
