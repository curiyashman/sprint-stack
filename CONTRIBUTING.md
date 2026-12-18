# Contributing

This repository is **maintainer-gated**. Forks and pull requests are welcome; merges are reviewed.

## Rules

1. **Edit `source/` and `tools/`, never `skills/` by hand.** `skills/` is generated: run `python3 source/build.py` and commit the regenerated output with your change.
2. **Keep it lean.** A new skill, file type, or script command needs a reason a small tool can't do without. Heavier process belongs in the full PDLC skills ([`sdlc-yash`](https://github.com/curiyashman/sdlc-yash)).
3. **Stay tool-agnostic.** Skills never hard-code a stack, host, or product.
4. **Open an issue first** (or ask) before large rewrites.
5. **Checks must pass:**

```bash
python3 source/build.py --check
python3 -m unittest discover tests
python3 tools/lean.py check --root examples/sample-tool/docs/lean
```

## Maintainer

PRs are reviewed by [@curiyashman](https://github.com/curiyashman).
