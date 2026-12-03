# Local export boundary

Private delivery is human-authorized, but not successful. The restricted
credential process ran only after direct authorization and execution approval.
Authenticated owner is shw097 (account ID 219498218). Private creation returned
HTTP 403; final authenticated repository lookup returned HTTP 404. No push
was attempted; no remote commit/ref/blob or repository creation was verified.
No Git remote is configured. Token bytes were never displayed, saved or committed.
Historical pre-authorization records remain preserved and are not current status.

The local staging allowlist is limited to `.gitignore`, `.gitattributes`,
`README.md`, `docs/source-index.json`, `migration.md`, `openspec/` and
`delivery/`. Original source corpus bytes, donor packages, secrets, profile
databases, auth/config caches, portable tools and Pilot/protected roots remain
outside the export.

The W-local audit `.local/scan_export.py` checks staged paths, reparse points,
staged-versus-working bytes, known secret patterns, and existing Git-history
blobs, all tracked paths/bytes and historical paths. It never reads the secret input. Its observed result is saved outside
the committed candidate in `W/evidence/export-review.json`; the final local
commit receipt is also outside the candidate, avoiding self-hash cycles.

The initial 82 staged/working byte mismatches were preserved, then fixed with
repo-local `* -text` attributes before committing. Raw evidence was not edited
to hide the mismatch.

Known-pattern scanning and explicit allowlisting are not proof that all
possible secrets are absent, a rights clearance, PEP, execution permission, or
product qualification. Paths identifying the authorized credential input and
local source corpus are retained for this Owner's private recovery checkpoint;
they are metadata, not credential values. Review recipient-specific
de-identification before any sharing beyond that scope.

Reviewer snapshots and findings remain raw evidence for those exact snapshots.
FR-01 was repaired by Main only; subsequent report edits and FIND-10 are not
presented as having received independent acceptance.
