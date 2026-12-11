"""Merge single-artwork recognition files into one, in the order given.
Usage: python3 merge.py out.mind.json ../media/t/archer.mind.json ../media/t/tower.mind.json ...
The order must match the PIECES list in ../index.html."""
import sys, msgpack
out, *ins = sys.argv[1:]
data = [msgpack.unpackb(open(f, 'rb').read(), raw=False) for f in ins]
merged = {'v': data[0]['v'], 'dataList': [t for d in data for t in d['dataList']]}
open(out, 'wb').write(msgpack.packb(merged, use_bin_type=True))
print('merged', len(merged['dataList']), 'targets into', out)
