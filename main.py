import bisect, glob
a, = glob.glob('/input/*')
for line in list(open(a))[2::2]:
    d = []
    for line in map(int, line.split()):d[(x:=bisect.bisect(d, line-1)):x + 1] = line,
    print(len(d), file = open(a.replace('in', 'out'), 'a'))