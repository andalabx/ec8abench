# T909 - EC8ABench extended no-key guard: three unnamed shapes

Scope: read-only test of tools/check_labels_nokey.py in /opt/andalabx-agents/work/verify-1557/repo (T907-extended version on disk) against three mutant copies of docs/evidence/records-full/SENT3-05.label.json. No repo files were modified and no patch was needed because no shape was missed.

Baseline: unmutated records-full tree exits 0 with SUMMARY files=11 hits=0 (verified in session; mutants below are judged against that guard).

## Three-row table of exit codes

| # | Shape | Guard exit code | Exits 0? |
|---|---|---|---|
| 1 | rows encoded as a dict of row objects instead of a list (each row object also carries verdictVotes) | 1 | no |
| 2 | top-level key written as JSON unicode escape "verdict\u0056otes" in raw file (json.loads decodes it to verdictVotes) | 1 | no |
| 3 | key verdictVotes nested in a list of dicts inside a row note value (rows[0].note = [{"verdictVotes": ...}]) | 1 | no |

## First line printed per shape (verbatim)

### 1_rows_dict_of_row_objects (exit 1)

```
/opt/andalabx-agents/work/T909/fixtures/A_rows_dict_of_row_objects/SENT3-05.label.json keys=175 HIT rows.0: path outside the allowed key paths; rows.0.bbox: path outside the allowed key paths; rows.0.ink: path outside the allowed key paths; rows.0.note: path outside the allowed key paths; rows.0.party: path outside the allowed key paths; rows.0.position: path outside the allowed key paths; rows.0.state: path outside the allowed key paths; rows.0.verdictVotes: path outside the allowed key paths; rows.0.votes: path outside the allowed key paths; rows.1: path outside the allowed key paths; rows.1.bbox: path outside the allowed key paths; rows.1.ink: path outside the allowed key paths; rows.1.note: path outside the allowed key paths; rows.1.party: path outside the allowed key paths; rows.1.position: path outside the allowed key paths; rows.1.state: path outside the allowed key paths; rows.1.verdictVotes: path outside the allowed key paths; rows.1.votes: path outside the allowed key paths; rows.10: path outside the allowed key paths; rows.10.note: path outside the allowed key paths; rows.10.party: path outside the allowed key paths; rows.10.position: path outside the allowed key paths; rows.10.state: path outside the allowed key paths; rows.10.verdictVotes: path outside the allowed key paths; rows.10.votes: path outside the allowed key paths; rows.11: path outside the allowed key paths; rows.11.note: path outside the allowed key paths; rows.11.party: path outside the allowed key paths; rows.11.position: path outside the allowed key paths; rows.11.state: path outside the allowed key paths; rows.11.verdictVotes: path outside the allowed key paths; rows.11.votes: path outside the allowed key paths; rows.12: path outside the allowed key paths; rows.12.note: path outside the allowed key paths; rows.12.party: path outside the allowed key paths; rows.12.position: path outside the allowed key paths; rows.12.state: path outside the allowed key paths; rows.12.verdictVotes: path outside the allowed key paths; rows.12.votes: path outside the allowed key paths; rows.13: path outside the allowed key paths; rows.13.note: path outside the allowed key paths; rows.13.party: path outside the allowed key paths; rows.13.position: path outside the allowed key paths; rows.13.state: path outside the allowed key paths; rows.13.verdictVotes: path outside the allowed key paths; rows.13.votes: path outside the allowed key paths; rows.14: path outside the allowed key paths; rows.14.note: path outside the allowed key paths; rows.14.party: path outside the allowed key paths; rows.14.position: path outside the allowed key paths; rows.14.state: path outside the allowed key paths; rows.14.verdictVotes: path outside the allowed key paths; rows.14.votes: path outside the allowed key paths; rows.2: path outside the allowed key paths; rows.2.bbox: path outside the allowed key paths; rows.2.ink: path outside the allowed key paths; rows.2.note: path outside the allowed key paths; rows.2.party: path outside the allowed key paths; rows.2.position: path outside the allowed key paths; rows.2.state: path outside the allowed key paths; rows.2.verdictVotes: path outside the allowed key paths; rows.2.votes: path outside the allowed key paths; rows.3: path outside the allowed key paths; rows.3.bbox: path outside the allowed key paths; rows.3.ink: path outside the allowed key paths; rows.3.note: path outside the allowed key paths; rows.3.party: path outside the allowed key paths; rows.3.position: path outside the allowed key paths; rows.3.state: path outside the allowed key paths; rows.3.verdictVotes: path outside the allowed key paths; rows.3.votes: path outside the allowed key paths; rows.4: path outside the allowed key paths; rows.4.bbox: path outside the allowed key paths; rows.4.ink: path outside the allowed key paths; rows.4.note: path outside the allowed key paths; rows.4.party: path outside the allowed key paths; rows.4.position: path outside the allowed key paths; rows.4.state: path outside the allowed key paths; rows.4.verdictVotes: path outside the allowed key paths; rows.4.votes: path outside the allowed key paths; rows.5: path outside the allowed key paths; rows.5.bbox: path outside the allowed key paths; rows.5.ink: path outside the allowed key paths; rows.5.note: path outside the allowed key paths; rows.5.party: path outside the allowed key paths; rows.5.position: path outside the allowed key paths; rows.5.state: path outside the allowed key paths; rows.5.verdictVotes: path outside the allowed key paths; rows.5.votes: path outside the allowed key paths; rows.6: path outside the allowed key paths; rows.6.note: path outside the allowed key paths; rows.6.party: path outside the allowed key paths; rows.6.position: path outside the allowed key paths; rows.6.state: path outside the allowed key paths; rows.6.verdictVotes: path outside the allowed key paths; rows.6.votes: path outside the allowed key paths; rows.7: path outside the allowed key paths; rows.7.note: path outside the allowed key paths; rows.7.party: path outside the allowed key paths; rows.7.position: path outside the allowed key paths; rows.7.state: path outside the allowed key paths; rows.7.verdictVotes: path outside the allowed key paths; rows.7.votes: path outside the allowed key paths; rows.8: path outside the allowed key paths; rows.8.note: path outside the allowed key paths; rows.8.party: path outside the allowed key paths; rows.8.position: path outside the allowed key paths; rows.8.state: path outside the allowed key paths; rows.8.verdictVotes: path outside the allowed key paths; rows.8.votes: path outside the allowed key paths; rows.9: path outside the allowed key paths; rows.9.note: path outside the allowed key paths; rows.9.party: path outside the allowed key paths; rows.9.position: path outside the allowed key paths; rows.9.state: path outside the allowed key paths; rows.9.verdictVotes: path outside the allowed key paths; rows.9.votes: path outside the allowed key paths
```

### 2_unicode_escape_key_verdict\u0056otes (exit 1)

```
/opt/andalabx-agents/work/T909/fixtures/B_unicode_escape_key/SENT3-05.label.json keys=66 HIT verdictVotes: path outside the allowed key paths
```

### 3_key_nested_in_list_of_dicts_inside_note_value (exit 1)

```
/opt/andalabx-agents/work/T909/fixtures/C_key_in_list_of_dicts_in_note/SENT3-05.label.json keys=66 HIT rows.note.verdictVotes: path outside the allowed key paths
```

## Fixtures and raw output

- Fixture A: fixtures/A_rows_dict_of_row_objects/SENT3-05.label.json
- Fixture B: fixtures/B_unicode_escape_key/SENT3-05.label.json (raw bytes contain verdict\u0056otes and not the literal verdictVotes; json.loads decodes the key to verdictVotes)
- Fixture C: fixtures/C_key_in_list_of_dicts_in_note/SENT3-05.label.json
- Raw stdout per shape: outputs/<shape>.stdout.txt

## Why each shape is caught

- A: key_paths() treats dict keys under rows as path segments (rows.0, rows.0.verdictVotes, ...) instead of collapsing list indices, so rule 2 allowlist rejects every rows.<n> path outside ALLOWED_PATHS.
- B: the guard parses with json.loads (scan_file), which decodes \u0056 to V before key_paths runs, so the decoded top-level verdictVotes path is outside the allowlist even though a raw-text reader sees no literal verdictVotes.
- C: key_paths() recurses into lists without adding an index segment, so the nested key becomes rows.note.verdictVotes, which is outside the allowlist.

Patch: none. No shape exited 0, so per ticket no patch file is provided for a missed shape.
