"""A/B timing demo. Four bars per rhythm, 120 BPM, six pulses per beat."""
import math, random, struct, wave
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
A,B = run_path(str(base/"rhythms.py"))["family"](32)
rate = 24000
samples = [0.] * (rate*16)
rng = random.Random(96)
for p in range(192):
    hat = p%96 in (A if p<96 else B)
    beat = p%6 == 0
    if not (hat or beat):
        continue
    last = 0
    for j in range(rate//12):
        t = j/rate
        v = 0
        if beat:
            v += (.45 if p%24==0 else .24)*math.sin(2*math.pi*(95*t+1.7*(1-math.exp(-80*t))))*math.exp(-45*t)
        if hat:
            x = rng.uniform(-1,1)
            v += .22*(x-last)*math.exp(-75*t)
            last = x
        samples[2000*p+j] = v
with wave.open(str(base/"AB.wav"),"wb") as out:
    out.setparams((1,2,rate,0,"NONE","NONE"))
    out.writeframes(struct.pack("<%dh"%len(samples),*(round(x*32000) for x in samples)))


def vlq(n):
    b=[n&127]
    while n>>7:
        n >>= 7
        b.append(128|(n&127))
    return bytes(reversed(b))


for name, rhythm in zip("AB",(A,B)):
    track = bytearray.fromhex("00 FF 51 03 07 A1 20 00 FF 58 04 04 02 18 08")
    now=0
    for p in rhythm:
        track.extend(vlq(p*80-now)+bytes([0x99,42,96,40,0x89,42,0]))
        now=p*80+40
    track.extend(vlq(96*80-now)+bytes.fromhex("FF 2F 00"))
    (base/f"{name}.mid").write_bytes(bytes.fromhex("4D546864 00000006 0000 0001 01E0 4D54726B")+struct.pack(">I",len(track))+track)
