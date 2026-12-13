from glob import *
import re
p = glob("/input/*")[0]
a = ""
for g in re.split(r"\d+ \d+\n", open(p).read())[1:]:
    w = g.find("\n") + 1
    g += "\n" * w
    d = {g.find("S"): 0}
    q = list(d)
    for x in q:
        for j in [x + 1, x - 1, x + w, x - w]:
            if g[j] > "#" and j not in d:
                d[j] = d[x] + 1
                q.append(j)
    a += "%s\n" % d.get(g.find("E"), -1)
open("/output/" + p[7:-2] + "out", "w").write(a)
