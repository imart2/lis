import bisect, glob
b, = glob.glob('/input/*')
for line in list(open(b))[2::2]:
    c = []
    for line in map(int, line.split()):c[(n:=bisect.bisect(c, line-1)):n + 1] = line,
    print(len(c), file = open(b.replace('in', 'out'), 'a'))