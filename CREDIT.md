# Research credit and scope

**soyo-seoul** directed the project, selected the music research question,
requested independent construction and review, and authorized this release.

The contribution presented here is an explicit constrained family and its
verification. The basic homometry mechanisms and the binary counting
identities have substantial prior art. We make no claim of priority or
of a classification of all rhythms.

- [Toussaint, pp. 14–15 and 23](https://cgm.cs.mcgill.ca/~godfried/publications/rhythm-melody-voice-leading.pdf) discusses distinct distances per onset, their sum and prescribed vectors.
- [O'Rourke, Taslakian and Toussaint](https://cccg.ca/proceedings/2008/paper24.pdf) study infinite homometric rhythm families and isospectral vertices.
- [Jedrzejewski and Johnson](https://arxiv.org/abs/1304.6608) give Z-related set constructions.
- [Averkov and Langfeld, Proposition 1.1](https://arxiv.org/abs/1412.7676) and [Rosenblatt and Seymour](https://doi.org/10.1137/0603035) provide direct-sum and algebraic context.
- [Cameron, Cilleruelo and Serra, Theorem 1.1](https://ems.press/content/serial-article-files/38197) gives the odd case after conversion to centered triples. [Sjöland, §4](https://arxiv.org/abs/1408.1058) uses the binary indicator. See the proof for counting conventions.

## AI assistance

Gemini Neon High and Claude Opus 5.6 High independently proposed the
same nine-delay construction and later reviewed the core argument.
Codex developed the seven-delay and block constructions, checked the
formulas, supplied the short witnesses, wrote the programs and research
note, and generated the audio examples. The restricted orbit count was
added by Codex after those reviews and checked on small primes.
These are AI-assisted checks without external human peer review.

## v1.1.0 · Exact lengths

The project owner requested the general-length extension. Codex constructed
the H5 witnesses and interpolation argument. Claude Opus 5.6 High and
Gemini Neon High supplied independent checkers and reviewed each other's
reasoning. The proof was edited from the Claude review. Both checkers
use the same input words. A manual transcription objection was reconciled
against the staged file using the Gemini checker's explicit gap sums.
The SHA-256 below refers to the LF version of H5.py in the release ZIP.

    4c06a524dc9e7c7454d7ea7c5cc7d950dbb736184c9f90bd27a7957d4a942ac2

The H5 construction uses the classical reflected direct-sum mechanism
cited above.

## v1.1.1 · Catalogue comparison

After v1.1.0, soyo-seoul commissioned a separate AI-assisted literature
review. Gemini Neon High and Claude Opus 5.6 High independently supplied
catalogue checks (catalogue_neon.py and catalogue_opus.py respectively).
Codex ran the checks and compiled [the comparison](PRIOR_ART.md).
There has been no external human peer review. We make no priority claim.
