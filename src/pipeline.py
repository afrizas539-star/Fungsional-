from functools import reduce

def compose(*fungsi):
    return lambda nilai: reduce(lambda x, f: f(x), reversed(fungsi), nilai)

def pipe(nilai, *fungsi):
    return reduce(lambda x, f: f(x), fungsi, nilai)
