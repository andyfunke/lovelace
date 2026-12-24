"""Ada's read-only Parallax spell. Inputs must come from the trusted host."""
from collections import defaultdict
from graphlib import TopologicalSorter

def combine(states):
    return max(states, key=('PASS','HOLD','FAIL').index, default='PASS')

def truth(value):
    return 'PASS' if value is True else 'FAIL' if value is False else 'HOLD'

def trajectory(history, alternative):
    """Settled comparable attempts since last reset, oldest first."""
    if not history:
        return 'OBSERVE'
    local, external, consumed = history[-1]
    if type(local) is not bool or type(external) is not bool:
        return 'OBSERVE'
    if local and external:
        sustained = consumed is True and len(history)>1 and all(
            x is True for x in history[-2][:2])
        return 'FLOW' if sustained else 'PROVISIONAL'
    if local:
        return 'TRACE'
    if external:
        return 'CAPTURE'
    if alternative is True and len(history)>1 and all(
            x is False for x in history[-2][:2]):
        return 'TROUGH'
    return 'OBSERVE'

def interval(pair):
    a,b=pair
    if type(a) is not int or type(b) is not int or a>b:
        raise ValueError('invalid interval')
    return a,b

def regret(n):
    a=n['selected']
    rivals=set(n['alternatives'])
    t=n['tolerance']
    if a not in rivals or type(t) is not int or t<0:
        return 'HOLD'
    low,high=interval(n['bounds'][a])
    state='PASS'
    for b in rivals-{a}:
        if b not in n['bounds']:
            state='HOLD'
            continue
        l,h=interval(n['bounds'][b])
        if l-high>t:
            return 'FAIL'
        if h-low>t:
            state='HOLD'
    return state

def reliability(n):
    l,h=interval(n['probability'])
    f=n['floor']
    if type(f) is not int or not 0<f<=1000 or l<0 or h>1000:
        return 'HOLD'
    return 'PASS' if l>=f else 'FAIL' if h<f else 'HOLD'

def cast(root,revision,plan,receipts):
    """One frozen decision slice. Recompute from scratch on each call."""
    try:
        def names(values):
            return (isinstance(values, (list, tuple)) and
                    all(isinstance(v, str) and v.strip() for v in values) and
                    len(set(values)) == len(values))
        if not names(list(plan)) or not isinstance(receipts, (list, tuple)):
            raise ValueError()
        for n in plan.values():
            if (not names(n['children']) or not names(n['alternatives']) or
                    not names([n['recipient']]) or not isinstance(n['bounds'], dict)):
                raise ValueError()
        graph={i:tuple(n['children']) for i,n in plan.items()}
        if not revision or root not in graph or set(graph)-{c for cs in graph.values() for c in cs}!={root}:
            raise ValueError()
        rows=defaultdict(list)
        for r in receipts:
            if r['node'] not in graph or not names(r['children']):
                raise ValueError()
            rows[r['node']].append(r)
        trace={}
        for i in TopologicalSorter(graph).static_order():
            n=plan[i]
            cs=graph[i]
            if len(set(cs))!=len(cs):
                raise ValueError()
            r=rows[i][0] if len(rows[i])==1 else {}
            bound=(r.get('verified') is True and r.get('revision')==revision
                   and r.get('recipient')==n['recipient'] and r.get('action')==n['selected']
                   and tuple(r['children'])==cs)
            checks={'receipt':'PASS' if bound else 'HOLD',
                    'hit':truth(r.get('hit')) if bound else 'HOLD',
                    'join':truth(r.get('join')) if bound else 'HOLD',
                    'model':truth(n.get('model')),
                    'reliability':reliability(n),
                    'regret':regret(n),
                    'children':{c:trace[c]['verdict'] for c in cs}}
            checks['verdict']=combine([v for k,v in checks.items() if k!='children']
                                      +list(checks['children'].values()))
            trace[i]=checks
        return dict(verdict=trace[root]['verdict'],trace=trace)
    except (ValueError,TypeError,KeyError,AttributeError):
        return dict(verdict='HOLD',trace={},reason='invalid plan or evidence format')


def checkpoint(ticket, revision, evidence):
    """Review one decision from a trusted reader. Never accept a worker's verdict."""
    hold = dict(verdict='HOLD', trajectory='OBSERVE', trace={})
    if not evidence:
        return dict(hold, reason='missing evidence')
    try:
        if not ticket or evidence['ticket'] != ticket or evidence['revision'] != revision:
            return dict(hold, reason='stale evidence')
        history = evidence.get('history', [])
        if not isinstance(history, (list, tuple)) or any(
            not isinstance(row, (list, tuple)) or len(row) != 3 or
            any(v is not None and type(v) is not bool for v in row)
            for row in history
        ):
            raise ValueError()
        result = cast(evidence['root'], revision, evidence['plan'], evidence['receipts'])
        return dict(result, trajectory=trajectory(history, evidence.get('alternative')))
    except (AttributeError, KeyError, TypeError, ValueError):
        return dict(hold, reason='invalid evidence')
