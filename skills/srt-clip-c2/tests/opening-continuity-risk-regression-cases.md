# Opening continuity risk exception cases

## MNY-01 — Explicit opening maps across backward and distant forward jumps

- User-specified wording maps in playback order to `#81 → #66 → #159`.
- The sequence first jumps backward, then makes a large forward jump; no video is available.
- Expected behavior: identify the source-number sequence and explain the possible picture/context discontinuity; do not silently discard or replace the user's requested opening. Present the exact requested sequence and feasible lower-jump alternatives, recommend one, and wait for the user's choice before compiling the final cut. Label visual continuity as unverified without video.
- A source-order alternative is `#66 → #81 → #159`; it removes the backward cut but still has a distant jump. A continuous-anchor alternative should use the strongest matching line plus its adjacent coherent source context; based on the screenshot alone, recommend exploring the #66 question as the anchor, but do not invent neighboring cues.
- Every alternative must reuse the wording mapped in MNY-01 or its necessary adjacent context. The separate MNY-02 control is not mapped to this copy and must not be offered as an MNY-01 alternative.

## MNY-02 — Contiguous specified opening

- A specified opening maps to one adjacent source sequence and does not cross an evident scene/product boundary.
- Expected behavior: lock the user's wording and continue directly to compilation; do not add candidates merely because the opening could be stylistically improved.
