"""One catalog request per UTC day; keep 45 days. A failed run never touches saved data."""
import json, datetime, urllib.request, urllib.error, os, sys, tempfile

def main(path='data/downloads.json', opener=None, today=None):
    today = today or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    with open(path) as f:
        data = json.load(f)
    if today in data['snapshots']:
        return 'already saved'
    req = urllib.request.Request('https://otzaria.org/api/plugins', headers={'User-Agent': 'plugin-center-snapshot'})
    try:
        cat = json.load((opener or urllib.request.urlopen)(req, timeout=60))
    except urllib.error.HTTPError as e:
        if e.code == 503:
            return 'site closed (503), day skipped'
        raise
    if not isinstance(cat, list):
        raise ValueError('invalid catalog response')
    counts = {str(p['id']): p['downloadCount'] for p in cat if isinstance(p, dict) and type(p.get('id')) in (str, int) and p['id'] != '' and type(p.get('downloadCount')) is int and p['downloadCount'] >= 0}
    if not counts:
        raise SystemExit('no counts in catalog, not saving')
    snaps = data['snapshots']
    snaps[today] = counts
    first = data.setdefault('firstSeen', {})  # never pruned
    for i in counts:
        first.setdefault(i, today)
    data['snapshots'] = {d: snaps[d] for d in sorted(snaps)[-45:]}
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(path)))
    try:
        with os.fdopen(fd, 'w') as f:
            json.dump(data, f, separators=(',', ':'))
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    return 'saved %d' % len(counts)

if __name__ == '__main__':
    try:
        print(main())
    except (Exception, SystemExit) as e:
        message = (' '.join(str(e).split())[:300]).replace('%', '%25')
        print('::error title=Snapshot failed::%s: %s' % (type(e).__name__, message), file=sys.stderr)
        raise
