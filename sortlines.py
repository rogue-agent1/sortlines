#!/usr/bin/env python3
"""sortlines - Sort lines with multiple options. Zero deps."""
import sys
def main():
    reverse='-r' in sys.argv;numeric='-n' in sys.argv;unique='-u' in sys.argv
    files=[a for a in sys.argv[1:] if not a.startswith('-')]
    lines=[]
    for f in (files or ['/dev/stdin']):
        lines.extend(open(f).readlines() if f!='/dev/stdin' else sys.stdin.readlines())
    lines=[l.rstrip('\n') for l in lines]
    if unique:lines=list(dict.fromkeys(lines))
    if numeric:lines.sort(key=lambda x:float(x.split()[0]) if x.split() else 0,reverse=reverse)
    else:lines.sort(reverse=reverse)
    print('\n'.join(lines))
if __name__=='__main__':main()
