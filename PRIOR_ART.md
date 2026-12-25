# What was already available?

The [2018 catalogue](https://github.com/AlexPof/Z_n_Homometry/commit/eeb2b34ea108c5a700a69bfe9442dd3f5fec65d9)
and [author's description](https://alpof.wordpress.com/2018/11/02/the-z-relation-in-music/)
cover Z-related sets. We applied the [H5 tests](H5.md) to that data.
Group numbers below are labels in the files.

| Entry | Comparison |
| --- | --- |
| zn-26-9.txt, group 5588 | Matches the length-26 H5 pair up to rotation and reflection, DD = 61. |
| Length 27 | No qualifying pair found in the archive. The exclusion proof uses the separate exhaustive check in H5.py. |
| zn-28-10.txt, group 30775 | A qualifying pair with DD = 76. Coverage at 28 is partial. |
| zn-26-7.txt, group 1 and zn-26-9.txt, group 3 | Both raw delay sets of each respective size appear directly. The construction also transforms these seeds into rhythms. |

The scripts also check the length-32 pair in [Example 5.2](https://arxiv.org/abs/2104.11046).
It has equal H and DD = 184 and different D, but its gaps include 1 and 7.

The catalogue predates this project. The DD and D comparisons above are
our follow-up calculations. We found no earlier statement of the full
length classification in this review. That search cannot establish priority.

## Reproduce

Save the [pinned ZIP](https://raw.githubusercontent.com/AlexPof/Z_n_Homometry/eeb2b34ea108c5a700a69bfe9442dd3f5fec65d9/enumeration_results.zip)
as I-data.zip in the working directory. Verify its SHA-256 before running.
The archive is not redistributed here.

    86d8fbbb3ae17cdc8dc9365d78057af6ced36e966603c7a3a166d6da099fa762
    python catalogue_neon.py
    python catalogue_opus.py
