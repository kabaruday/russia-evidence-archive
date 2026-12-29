# Contributing

Corrections with citations are the lifeblood of this archive. Thank you for
checking our receipts.

## Ground rules

1. **Cite or it didn't happen.** Every correction, source addition, or claim
   dispute must include a source (URL/DOI + page or section). Issues without
   a citation are closed politely with guidance.
2. **Metadata, not full text.** Never paste copyrighted book/journal text or
   modern translations. Summarize in your own words; very short attributed
   quotations only.
3. **Honest verification status.** Mark a source `verified-full` only if you
   read it in full; abstracts/excerpts/catalogs are `abstract-only`.
4. **Hedge wording matters.** Chronicle tradition stays "according to the
   chronicle"; do not upgrade tradition to fact in a PR.
5. **One topic per PR.** Data changes only (`data/*.csv`, `episodes/*.md`),
   stable IDs are never reused, new IDs follow the existing pattern.
6. **License.** By contributing you agree your contribution is licensed
   CC BY 4.0 (data/text) or MIT (code).
7. **Maintainer verdict.** The maintainer decides every merge. Historiography
   disagreements are recorded in `data/disputed.csv` with positions and safe
   wording rather than settled by edit war.

## Ways to contribute

- **Correction** issue: target row ID, current value, proposed value, source.
- **Source addition** issue: full bibliography metadata + which claim/episode
  it supports + your access level (read in full / abstract only).
- **Claim dispute** issue: claim ID, alternative position, supporting source,
  proposed safe wording.
- **Good first issue:** verify one `unverified` bibliography entry against the
  publisher page and report what you actually saw.

CI validates CSV schema, unique IDs, and cross-references on every PR; it must
be green before review.
