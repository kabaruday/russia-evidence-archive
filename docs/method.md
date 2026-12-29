# Method

## Evidence classes (`claims.csv: evidence_class`)

- `strong` — supported by contemporary text, archaeology, or convergent
  scholarship as recorded in the episode dossier.
- `chronicle-tradition` — known through later chronicle tradition; cite with
  hedge wording ("according to the chronicle").
- `open-question` — genuinely unsettled in scholarship (etymology, location,
  degree of a group's role, causal weights).
- `interpretation` — our editorial model or inference; labelled as such, never
  presented as measured fact.
- `not-concludable` — claims the evidence does not support (e.g. projecting
  modern states or exclusive inheritance onto Kyivan Rus).

## Verification status

Bibliography (`bibliography.csv: verification_status`):
`verified-full` (read in full) · `verified-partial` (opened and checked in
part) · `abstract-only` (abstract/excerpt/catalog/index only) · `unverified`
(cited in a package but access not yet re-checked). The MVP extraction never
assigns `verified-full`; upgrading a row requires actually reading the source.

Claims (`claims.csv: verification_status`): `verified` ·
`partially-verified` · `unverified` · `disputed` · `corrected`. EP09–EP10
packages carry A/B/C/X grades; A maps to `partially-verified` (bounded to the
pages actually opened), B to `unverified`, X to `not-concludable`.

## Reading sources

Separate the time of the event, the time of writing, and the date of the
surviving manuscript. A law code shows intent, not uniform enforcement. An
artifact style is not an ethnic identity. A chronicle is a primary source for
its own century's historiography and a retrospective source for earlier
centuries. Per-episode guidance will appear on each `episodes/epXX.md` page as it unlocks after broadcast.

## Publication gate

Evidence pages publish only after the episode video airs (EP01 English: 2027-01-05). Rows for unaired
episodes carry `archive_status=ready-unpublished` in `data/episodes.csv`.

## Corrections

Every accepted correction is appended to `data/corrections.csv` and never
deleted. That log is the "living" part of the living archive.
