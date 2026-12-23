"""Append today's lifetime download counts; keep 45 days."""
import json, datetime, urllib.request
req = urllib.request.Request('https://otzaria.org/api/plugins', headers={'User-Agent': 'plugin-center-snapshot'})
cat = json.load(urllib.request.urlopen(req, timeout=60))
counts = {p['id']: p['downloadCount'] for p in cat if isinstance(p.get('downloadCount'), int)}
if not counts:
    raise SystemExit('no counts in catalog, not saving')
data = json.load(open('data/downloads.json'))
snaps = data['snapshots']
today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
snaps[today] = counts
first = data.setdefault('firstSeen', {})  # never pruned
for i in counts:
    first.setdefault(i, today)
data['snapshots'] = {d: snaps[d] for d in sorted(snaps)[-45:]}
json.dump(data, open('data/downloads.json', 'w'), separators=(',', ':'))
