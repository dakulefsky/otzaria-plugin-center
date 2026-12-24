"""One catalog request per UTC day; keep 45 days. A failed run never touches saved data."""
import json, datetime, urllib.request, urllib.error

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
    counts = {p['id']: p['downloadCount'] for p in cat if isinstance(p.get('downloadCount'), int)}
    if not counts:
        raise SystemExit('no counts in catalog, not saving')
    snaps = data['snapshots']
    snaps[today] = counts
    first = data.setdefault('firstSeen', {})  # never pruned
    for i in counts:
        first.setdefault(i, today)
    data['snapshots'] = {d: snaps[d] for d in sorted(snaps)[-45:]}
    with open(path, 'w') as f:
        json.dump(data, f, separators=(',', ':'))
    return 'saved %d' % len(counts)

if __name__ == '__main__':
    print(main())
