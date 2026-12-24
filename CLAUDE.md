# Lapcraft

Ed is this project's video editor agent (`.claude/agents/ed.md`).

- When the user shares a Lapcraft video, clip or frame, or a new one is generated, have the
  `ed` agent review it before calling it ready. This is a standing request from the user.
- Pass Ed the file path or generation ID, any product reference, and anything the user said
  about it. Give the user Ed's verdict without softening it.
- If the `ed` agent isn't available, read `.claude/agents/ed.md` and do the review yourself.
- When the user changes a video rule, update `.claude/agents/ed.md`.
