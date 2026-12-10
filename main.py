'Resolve explicit JSON Pointer paths against fictional structured model responses and report missing paths.'
import argparse, json, re, math, unicodedata, hashlib, struct
from pathlib import Path
from collections import Counter, defaultdict
from decimal import Decimal

def require(ok, message='invalid input'):
    if not ok: raise ValueError(message)

def fields(x, keys):
    require(isinstance(x, dict) and set(x) == set(keys.split()), 'invalid fields')
    return x

def rows(x, limit=10000):
    require(isinstance(x, list) and len(x) <= limit, 'invalid list')
    return x

def integer(x, low=0, high=10**12):
    require(type(x) is int and low <= x <= high, 'invalid integer')
    return x

def label(x):
    require(isinstance(x, str) and 0 < len(x) <= 128 and not any(unicodedata.category(c).startswith('C') for c in x), 'invalid label')
    return x

def unique_pairs(pairs):
    out = {}
    for k,v in pairs:
        require(k not in out, 'duplicate JSON key')
        out[k] = v
    return out

def reject_constant(value):
    raise ValueError('nonfinite constant')

def parse_json(data):
    return json.loads(data, object_pairs_hook=unique_pairs, parse_constant=reject_constant)

def analyze(p):
    fields(p,'document pointers'); results=[]; output_size=2
    for pointer in rows(p['pointers'],100):
        require(isinstance(pointer,str) and len(pointer)<=1000 and (pointer=='' or pointer.startswith('/')))
        parts=[] if pointer=='' else pointer[1:].split('/'); require(len(parts)<=64)
        require(all(not re.search(r'~(?![01])',part) for part in parts),'invalid pointer escape')
        node=p['document']; found=True
        for part in parts:
            key=part.replace('~1','/').replace('~0','~')
            if isinstance(node,dict) and key in node: node=node[key]
            elif isinstance(node,list) and re.fullmatch(r'0|[1-9][0-9]{0,8}',key) and int(key)<len(node): node=node[int(key)]
            else: found=False; break
        item={'pointer':pointer,'found':found,**({'value':node} if found else {})}
        output_size+=len(json.dumps(item,allow_nan=False))+2
        require(output_size<=4_000_000,'output too large')
        results.append(item)
    return {'results':results}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file(), 'regular file required')
        with args.input.open('rb') as stream: data=stream.read(2_000_001)
        require(len(data)<=2_000_000, 'input too large')
        print(json.dumps(analyze(parse_json(data)), indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, OverflowError, RecursionError):
        parser.exit(2, 'Invalid input\n')

if __name__=='__main__': main()
