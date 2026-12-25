"""Check the binary identity on every binary word of lengths 3..12."""
from itertools import product
from collections import Counter
from pathlib import Path
from runpy import run_path
import wave
base = Path(__file__).resolve().parent
if not __debug__: raise SystemExit("Run without -O")
cases = 0
for m in range(3,13):
    for bits in product((0,1),repeat=m):
        n = 3*m
        A = [3*i+b for i,b in enumerate(bits)]
        dd = sum(len({min((x-y)%n,(y-x)%n) for y in A if x!=y}) for x in A)
        directed = Counter((y-x)%n for x in A for y in A)
        T = [m-directed[3*r] for r in range(m)]
        predicted = m*(m-1)-sum(m-T[r]-T[2*r]//2 for r in range(1,(m+1)//2))
        assert predicted == dd
        cases += 1
print(cases,"binary words PASS")
with wave.open(str(base/"AB.wav"),"rb") as audio:
    assert audio.getnframes()/audio.getframerate()==16
for name,expected in zip("AB",run_path(str(base/"rhythms.py"))["family"](32)):
    data = (base/f"{name}.mid").read_bytes()
    assert len(data)-22 == int.from_bytes(data[18:22],"big")
    stream = iter(data[37:])
    t=0
    def delta():
        n=0
        while True:
            b=next(stream)
            n=n*128+(b&127)
            if b<128:return n
    for i in expected:
        t+=delta()
        assert t==80*i and bytes(next(stream) for _ in range(7))==bytes([153,42,96,40,137,42,0])
        t+=40
    assert t+delta()==7680 and bytes(stream)==bytes([255,47,0])
print("MIDI and WAV PASS")
