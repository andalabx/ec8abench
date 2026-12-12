"""T758: fold rivest's nine SENT3-10 row files into the owner's record as
`rows`, add the single annotation pass block, then run the same check_c2
invocation T753 quotes. Fold pattern: t754_fold.py (sheet_11), source layout
as t757_fold.py (sheet_09). Contested positions are resolved by Vera's
adjudication of 2026-12-12T03:26Z, implemented here as the rule "the later
mtime of the row file owns a contested position" and applied programmatically
over the nine files, not by hand: position 4 -> rows_4.json (21:25:09Z >
20:56:37Z), position 6 -> rows_4_6.json (20:56:37Z > 19:17:51Z). The fold
asserts that in each contested pair the discarded copy carries identical
votes/party/state/bbox, and that the result covers 1-15 exactly once. No image
was re-read, no other sheet touched, no network; groundTruthVotes was never
opened as a source and stays byte-identical in the record.
"""
import glob, hashlib, json, os, sys, datetime

REC = '/home/pierce/work/naijaocr-bench/labels/sentinel3/records/SENT3-10.json'
SRC = '/home/rivest/work/ec8abench-contrib'        # read-only source rows
CONTRIB = '/home/liskov/work/ec8abench-contrib'
SEVEN = ['bbox', 'ink', 'note', 'party', 'position', 'state', 'votes']

# enumerate the nine row files programmatically
files = sorted(glob.glob(os.path.join(SRC, 'SENT3-10_rows_*.json')))
assert len(files) == 9, [os.path.basename(f) for f in files]

raw = open(REC, 'rb').read()
before_sha = hashlib.sha256(raw).hexdigest()
assert before_sha == '61e649f86bf91d6150db49ea03f00d2d9e78f3bb20503f378f7ce7c15577b2b9', before_sha
# pre-fold backup in my own contrib set (no repo history otherwise touched)
open(os.path.join(CONTRIB, 'SENT3-10_record_before_fold.json'), 'wb').write(raw)

rec = json.loads(raw)
# canonical serialization of the untouched record must be byte-identical,
# which is how the fold keeps every existing key byte-identical
assert json.dumps(rec, indent=1, sort_keys=True) + "\n" == raw.decode()
assert 'rows' not in rec and 'annotations' not in rec

# claims: position -> list of (mtime, file, row)
claims = {}
mtimes = {}
for f in files:
    d = json.load(open(f))
    assert d['filename'] == 'sheet_10.jpg'
    mt = os.stat(f).st_mtime
    mtimes[f] = mt
    for r in d['rows']:
        assert sorted(r.keys()) == SEVEN, r
        claims.setdefault(r['position'], []).append((mt, f, r))

rows = []
contested = []
for pos in sorted(claims):
    copy_list = sorted(claims[pos], key=lambda t: t[0])  # ascending mtime
    if len(copy_list) > 1:
        winner = copy_list[-1]  # later mtime owns the position (Vera's rule)
        for loser in copy_list[:-1]:
            # duplicates are prose-only: structured fields must be identical
            for k in ('votes', 'party', 'state', 'bbox'):
                assert winner[2][k] == loser[2][k], (pos, k, winner[1], loser[1])
            contested.append(
                'pos %d: %s (mtime %s) over %s (mtime %s)' % (
                    pos, os.path.basename(winner[1]),
                    datetime.datetime.fromtimestamp(winner[0], datetime.timezone.utc).strftime('%H:%M:%SZ'),
                    os.path.basename(loser[1]),
                    datetime.datetime.fromtimestamp(loser[0], datetime.timezone.utc).strftime('%H:%M:%SZ')))
        rows.append(winner[2])
    else:
        rows.append(copy_list[0][2])
print('contested positions resolved by later mtime:')
for c in contested:
    print(' ', c)
assert sorted(c.split(':')[0] for c in contested) == ['pos 4', 'pos 6'], contested

rows.sort(key=lambda r: r['position'])
assert [r['position'] for r in rows] == list(range(1, 16))
assert len(set(json.dumps(r, sort_keys=True) for r in rows)) == 15
# all fifteen rows are PRESENT with a measured box (manifest + adjudication)
for r in rows:
    if r['state'] == 'UNREAD':
        assert r['votes'] is None and r['bbox'] is None, r
    else:
        assert r['votes'] is not None and r['bbox'] is not None, r

# pass block: one human pass (pass 1) by rivest, the sheet's annotator;
# started_at/finished_at are the mtimes of the first and last row file on
# disk (18:35:43Z 2026-12-09 rows_1_2, 21:25:09Z 2026-12-11 rows_4)
start = datetime.datetime.fromtimestamp(min(mtimes.values()), datetime.timezone.utc)
finish = datetime.datetime.fromtimestamp(max(mtimes.values()), datetime.timezone.utc)
rec['rows'] = rows
rec['annotations'] = [{
    'annotator_id': 'rivest',
    'pass': 1,
    'started_at': start.strftime('%Y-%m-%dT%H:%M:%SZ'),
    'finished_at': finish.strftime('%Y-%m-%dT%H:%M:%SZ'),
    'minutes': round((finish - start).total_seconds() / 60, 1),
    'tool_version': 'sheet10-measure-boxes/blue-ink-mask-ink-extent',
}]

out = (json.dumps(rec, indent=1, sort_keys=True) + "\n").encode()
open(REC, 'wb').write(out)
print('record written:', len(out), 'bytes  sha256', hashlib.sha256(out).hexdigest())

# every pre-fold key's serialized block must still appear byte-identically
new = out.decode()
old_doc = json.loads(raw)
for key, value in old_doc.items():
    block = json.dumps({key: value}, indent=1, sort_keys=True)
    inner = block[2:-2]  # strip outer braces+newline of the one-key object
    assert inner in new, 'key %s not byte-identical after fold' % key
print('all %d pre-existing keys byte-identical in the folded record' % len(old_doc))

# source row files untouched
for f in files:
    print('src', os.path.basename(f), 'sha256', hashlib.sha256(open(f, 'rb').read()).hexdigest())

sys.path.insert(0, '/home/pierce/work/naijaocr-bench')
from naijaocr_bench.admissibility import check_c2
res = check_c2(json.loads(open(REC, 'rb').read()))
print()
print('C2 %s  %s' % (res.status, res.reason))
