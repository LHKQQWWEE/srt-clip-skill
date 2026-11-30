# C2 Universal Current Release

## Skill / Plugin 0.4.53 / Core 0.4.7

- Fixed the .agents mirror so both package metadata files referenced by stored SHA-256 entries are present and byte-identical to the canonical package files.
- Made sha256-lf-normalized-v1 explicit across runtime manifests and execution summaries. Validation now fails closed when a recorded path is absent or a stored hash does not match.
- Kept the confirmed business rules unchanged.
