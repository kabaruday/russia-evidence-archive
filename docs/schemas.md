# Schemas

CSV is the source of truth. One row = one fact/claim/source. IDs are stable
and never reused. Multi-value fields use `;` separators.

## episodes.csv
`episode_id, series, phase, title_id, title_en, period_start, period_end,
status, archive_status, video_url_id, video_url_en, product_url, archive_page,
claims_count, sources_count, last_reviewed`
- `status`: written / produced / published (video state).
- `archive_status`: ready-unpublished / published (evidence-page gate).

## chronology.csv
`event_id, episode_id, date_start, date_end, date_label, date_certainty,
event_en, event_id_text, place, evidence_class, source_ids, note`
- `date_certainty`: exact / approx / traditional / disputed.
- Empty `source_ids` means the source package cited no source for that row;
  the note flags it as needing a citation. This is a known debt, not a pass.

## bibliography.csv
`source_id, type, authors, title, citation_full, year, publisher_or_journal,
doi_or_url, language, episodes_used, verification_status, accessed_date, notes`
- `citation_full` preserves the package's original citation text (metadata
  only). `authors`/`title`/`year` are best-effort parses of it.
- Deduplication key: DOI/URL when present, else normalized citation text.

## claims.csv
`claim_id, episode_id, claim_en, claim_id_text, evidence_class,
verification_status, source_ids, hedge_wording, last_checked, checker`
See `docs/method.md` for class/status vocabularies.

## disputed.csv
`claim_id, positions, who_holds, our_wording, status`

## institutions.csv
`institution_id, name_en, name_id, name_native, type, founded, dissolved,
function_summary, episodes, source_ids`

## glossary.csv
`term, definition_en, definition_id, variants, episode_first_used, episodes`

## corrections.csv
`correction_id, date, target, old_value, new_value, reason, source_ids,
reported_by, applied_in`
