# Primitive homometric rhythms with different local distance counts

**[soyo-seoul](https://github.com/soyo-seoul)** · MUS-002 · v1.1.1

[Prior art and reproducible catalogue comparison](PRIOR_ART.md) · Earlier catalogues contain individual witnesses. The exact length classification is the focus here.

**[Exact length theorem](H5.md)** · With all three gap sizes required, primitive pairs with equal gap histograms, equal pairwise distances counted with multiplicities, equal sums of local counts and different local count distributions exist exactly at **26 and every length from 28 onward**. The number of onsets may vary. Run python H5.py for the finite part and interpolation table.

## Fixed onset count construction

For every integer **m ≥ 12**, there are two m-onset rhythms on **3m pulses**
with all gaps 2, 3 and 4, no repeating subcycle, and identical counts of
each pairwise distance. The total number of distinct distances seen from
individual onsets also agrees. The distribution of these local counts differs.

[Proof and short witnesses](PROOF.md) · [Attribution and prior work](CREDIT.md) · [Download the comparison](AB.wav)

## Listen to the 96-pulse example

The first eight seconds of [AB.wav](AB.wav) play A and the next eight play B.
Each uses four bars of 4/4 at 120 BPM with six grid pulses per beat. The low
reference beat is excluded from the mathematics. Import [A.mid](A.mid) and
[B.mid](B.mid) separately for the actual hi-hat patterns.

|Quantity|A|B|
|---|---:|---:|
|Onsets|32|32|
|Gaps of sizes 2, 3 and 4|4, 24, 4|4, 24, 4|
|Sum of local distance counts|767|767|
|Onsets seeing 31 distinct distances|4|3|

Start with one onset every three pulses. Delay selected onsets by one
pulse. The proof identifies which information is fixed by the global
distance histogram and constructs pairs where local counts still differ.
For a subfamily on 75q pulses with q odd and at least 3, the difference in
multiplicity of the largest local count grows as q−1 while no run of
equal gaps exceeds 36. The counting corollary concerns this construction
only. No listener experiment is claimed.

## Reproduce

Use Python 3.10 or later with assertions enabled. No network or packages
are required. Run from this directory.

~~~sh
python verify.py
python rhythms.py
python blocks.py
python test_demo.py
~~~

The verifier reads the short witnesses directly from the proof, checks both
parities on 32,766 binary words, compares primitive cyclic blocks and counts
small orbits. The other programs use direct distances and check the audio
duration and MIDI timing. The proof addresses the unbounded parameters.

Optional commands are python small.py to search for short witnesses and
python demo.py to regenerate the three music files in place.

## Cite

**soyo-seoul**, *Primitive homometric rhythms with different local distance
counts*, MUS-002, [v1.1.1](https://github.com/soyo-seoul/primitive-homometric-rhythms/releases/tag/v1.1.1).
Please retain the original references and specify the exact version used.
