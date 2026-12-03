from pathlib import Path

PROGRAM = Path('day2.input').read_text()
WAYPTS = ''.join(['roygbv'] * 1000)

def pt1():
    waypts = WAYPTS
    dist = 0
    for p in PROGRAM:
        idx = waypts.find(p,1)
        dist += idx
        waypts = waypts[idx:]
    print(dist)

def pt2():
    global PROGRAM
    PROGRAM = ''.join(sorted(PROGRAM, key=lambda x: 'rvbgyo'.index(x)))
    pt1()

if __name__ == '__main__':
    pt1()
    pt2()
