# The Offer Control™ Manifesto

**Current version: v0.2.1 (beta), 2026-11-30**
Read it: https://manifesto.offercontrol.ai/

By Josh Levurge · Offers and Systems™

This repository is the version history of *The Offer Control™ Manifesto*. Every edition is a git tag, and every PDF is listed below with its SHA-256 hash, so anyone can check that the copy they hold is the one that was published.

## Versions

| Version | Date | Title | File | SHA-256 |
|---|---|---|---|---|
| **v0.2.1** (current) | 2026-11-30 | The Offer Control™ Manifesto | `The-Offer-Control-Manifesto.pdf` | `6edc415369781e3b25572b210767fa0794a92a68aa0cc13020e57c29779d8074` |
| v0.2.0 | 2026-11-30 | The Offer Control™ Manifesto | `The-Offer-Control-Manifesto.pdf` (tag v0.2.0) | `c5c13631993c0213009b8cfb5bbe47ef96437dea450a2be34f2c23316bc97d10` |
| v0.1.0 | 2026-11-30 | The Offer Control™ Standard | `The-Offer-Control-Standard.pdf` (tag v0.1.0) | `a87d14be95cdd94c198fcecb3c3d7646fd4bcbd554c8e22db35a0156dec8a78b` |

Full notes: [CHANGELOG.md](CHANGELOG.md).

## How versions work

The manifesto evolves as new offers are researched and built in the wild. Versions follow `MAJOR.MINOR.PATCH`:

- **MAJOR:** a principle is added, removed or changed in meaning. `1.0.0` = the first edition declared final.
- **MINOR:** a new edition, title or section, with the principles unchanged.
- **PATCH:** typos, layout or wording fixes that change no meaning.

Everything before `1.0.0` is **beta**.

## Layout

- `The-Offer-Control-Manifesto.pdf`: the current edition (the same file served at manifesto.offercontrol.ai).
- `VERSION`: the current version number.
- `source/`: the HTML the PDF is printed from, the render script, and the fonts (CMU Serif).
- Older editions are in the git tags (`git checkout v0.1.0`).

Every published version is also online at a fixed address that never changes: `https://manifesto.offercontrol.ai/v<version>/The-Offer-Control-Manifesto.pdf` (v0.1.0: `…/v0.1.0/The-Offer-Control-Standard.pdf`). The version is printed on the title page, in every page footer, and in the PDF's Subject field.

## Verify a copy

```
sha256sum The-Offer-Control-Manifesto.pdf
```

The result must match the table above.

---

© 2026 Offers and Systems LLC. All rights reserved.
