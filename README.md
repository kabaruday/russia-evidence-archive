# Russia Evidence Archive

**The source layer behind The Ransom Atlas Russian history series.**

This repository publishes the *evidence layer* of a 36-episode Russian history
documentary series: structured chronology, a claim register with evidence
classes, a deduplicated bibliography with honest verification status, a
glossary, and a public corrections log. The narrative — novela, voiceover
scripts, Companion Atlas PDFs — is sold separately; what is free here is the
receipts.

> Status: MVP datasets covering EP01–EP10 (c. 750–1825) are published now.
> Per-episode evidence pages unlock one by one, only after the corresponding
> video airs — EP01 (English) airs 2027-01-05. Until then every episode is
> marked `ready-unpublished` in `data/episodes.csv` and no `episodes/` pages
> are included in this repository.

## What's inside

| Path | Contents |
|---|---|
| `data/episodes.csv` | Episode register EP01–EP10 |
| `data/chronology.csv` | Testable chronology, one event per row, with source IDs |
| `data/bibliography.csv` | Deduplicated sources, metadata + citation only |
| `data/claims.csv` | Claim register: evidence class + verification status |
| `data/disputed.csv` | Curated open/disputed claims and our safe wording |
| `data/institutions.csv` | Institutions atlas (seed) |
| `data/glossary.csv` | Bilingual glossary |
| `data/corrections.csv` | Public corrections log (never deleted) |
| `episodes/epXX.md` | Per-episode evidence pages — unlock after each video airs (not yet included) |
| `docs/method.md` | Evidence classes and verification-status rules |
| `docs/schemas.md` | Field definitions for every dataset |

## Honesty rules

- A source we only saw as an abstract, excerpt, catalog entry, or index result
  is marked `abstract-only` or `unverified` — never `verified-full`.
- Chronicle tradition is labelled as such; use the hedge wording in
  `claims.csv` ("according to the chronicle") when citing those claims.
- No copyrighted full text is reproduced. Bibliography rows are metadata and
  citations; quotations, if any, are very short and attributed.
- English fields are translations of the Indonesian research packages and are
  pending native review; the Indonesian field is authoritative where they differ.

## Citing

Cite the dataset row ID (e.g. `CLM-EP01-02`, `CH-0002`, `BIB-0007`) plus this
repository. A `CITATION.cff` is included; Zenodo DOI archiving is planned per
release.

## License

Data and curated text: **CC BY 4.0** (see `LICENSE-DATA.md`).
Validation code in `scripts/`: **MIT** (see `LICENSE-CODE`).

## Contributing

Corrections with citations are welcome — see `CONTRIBUTING.md`. The maintainer
decides every merge.

---

## Ringkasan (Bahasa Indonesia)

Repositori ini membuka **lapisan bukti** serial Sejarah Rusia The Ransom Atlas: kronologi
terstruktur, register klaim berkelas bukti, bibliografi terdedup dengan status
verifikasi yang jujur, glosarium, dan log koreksi publik. Narasi (novela,
naskah VO, Companion Atlas) tetap produk berbayar; yang gratis di sini adalah
bukti-buktinya. MVP mencakup EP01–EP10 (±750–1825). Halaman bukti diterbitkan
setelah video episode tayang. Data berlisensi CC BY 4.0; koreksi bersitasi
diterima lewat issue template, keputusan merge tetap di maintainer.
