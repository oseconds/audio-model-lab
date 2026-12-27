"""Prepare a blank run, check exact audio identities, or score a filled run."""
import argparse
import csv
import hashlib
import statistics
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE/'data' if (HERE/'data/length.csv').is_file() else HERE.parents[1]/'data/2026-12-26-astra'
SETS = ('channel', 'timing', 'monitoring', 'length', 'mix', 'sequence')


@dataclass(frozen=True)
class Trial:
    group: str
    key: str
    response: str
    sha256: str
    baseline_excluded: bool = False


def index(data):
    items = {}
    for name in SETS:
        with (data/(name+'.csv')).open() as f:
            for row in csv.DictReader(f):
                path = name+'/'+row.get('file', 'sequence.wav')
                slot = row.get('slot', '1')
                code = path.split('/')[-1][0]
                group = name+'/'+row.get('mode',code) if name != 'sequence' else 'sequence'
                key = row.get('key', row.get('cue_expected'))
                response = row.get('response',row.get('observed'))
                baseline_excluded = row.get('status') == 'key_exposed'
                if name == 'length':
                    group = name+'/'+path.split('.')[-1]
                    if row['status'] == 'omitted':
                        response = 'OMIT'
                if baseline_excluded:
                    response = 'EXPOSED'
                if (path,slot) in items:
                    raise ValueError('Duplicate trial')
                items[path,slot] = Trial(group,key,response,row['sha256'],baseline_excluded)
    return items


def clean(s):
    return ' '.join(s.lower().split())


def report(items, answers, cohort='paired'):
    if cohort not in ('paired', 'independent'):
        raise ValueError('Unknown comparison cohort')
    by_group = defaultdict(list)
    for uid, trial in items.items():
        value = answers[uid].strip()
        if not value:
            raise ValueError('Empty response; use ?, OMIT or EXPOSED where applicable')
        excluded = value == 'EXPOSED' or (cohort == 'paired' and trial.baseline_excluded)
        by_group[trial.group].append((trial.key,value,excluded))
    for group, pairs in sorted(by_group.items()):
        eligible = [(k,v) for k,v,excluded in pairs if not excluded]
        valid = [(k,v) for k,v in eligible if v not in ('?', 'OMIT')]
        miss = sum(v=='OMIT' for _,v in eligible)
        abstain = len(eligible)-miss-len(valid)
        excluded = len(pairs)-len(eligible)
        prefix = f'{group:16} total {len(pairs):3} omitted {miss:2} abstained {abstain:2} excluded {excluded:2}'
        if group == 'timing/B':
            err = [abs(int(k)-int(v)) for k,v in valid]
            result = f'MAE {statistics.mean(err):.2f} BPM' if err else 'no BPM'
        elif group.startswith('length/'):
            hits = sum(a==b for k,v in valid for a,b in zip(clean(k).split(),clean(v).split()))
            result = f'{hits}/{5*len(valid)} markers, {sum(clean(k)==clean(v) for k,v in valid)} exact files'
        else:
            hits = sum(clean(k)==clean(v) for k,v in valid)
            label = 'cue matches' if group.startswith('channel/') else 'correct overall'
            result = f'{hits}/{len(eligible)} {label}, {len(valid)} answered'
        print(prefix, result)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('baseline','template','verify','score'))
    p.add_argument('path',type=Path,nargs='?')
    p.add_argument('--data',type=Path,default=DATA)
    p.add_argument('--cohort',choices=('paired','independent'),default='paired',
                   help='score only: paired excludes historically exposed keys; independent is for a fresh, uncontaminated review')
    a = p.parse_args()
    if a.cohort != 'paired' and a.action != 'score':
        p.error('--cohort independent is only for a fresh score run')
    items = index(a.data)
    if a.action == 'baseline':
        report(items, {u:r.response for u,r in items.items()})
        return
    if not a.path:
        p.error('Supply a path')
    if a.action == 'verify':
        files = {u[0]:r.sha256 for u,r in items.items()}
        for name,sha in files.items():
            if hashlib.sha256((a.path/name).read_bytes()).hexdigest()!=sha:
                raise ValueError('Audio mismatch: '+name)
        print(len(files),'file hashes matched')
    elif a.action == 'template':
        with a.path.open('x',newline='') as f:
            w = csv.writer(f,lineterminator='\n')
            w.writerow(['file','slot','response'])
            w.writerows((path,slot,'?') for path,slot in items)
    else:
        with a.path.open(encoding='utf-8-sig') as f:
            rows = list(csv.DictReader(f))
        answers = {(r['file'],r['slot']):r['response'] for r in rows}
        if len(rows)!=len(answers) or answers.keys()!=items.keys():
            raise ValueError('Mismatched trial list')
        report(items, answers, cohort=a.cohort)


if __name__ == '__main__':
    main()
