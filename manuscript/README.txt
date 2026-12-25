Mixed differences extend the theorem of Marosi and GPT on the Ehrhart suffix-swap conjecture of Lee, Vindas-Meléndez and Wang
Haobo Ma and Wenlin Zhang
Creative Commons Attribution 4.0 International (CC BY 4.0)

Build the seven-page note with Tectonic 0.17.0 using
    tectonic note.tex
or run pdflatex note.tex twice. The bibliography is inline.

Run the finite checks with Python 3.9 or later using
    python3 check.py

The program constructs the posets from the covers. The successive
differences of a strict chain of order ideals from empty to full are
the nonempty fibers of an order-preserving map. Counting those chains
gives the coefficients in the binomial basis. Multiplying the counting
series by (1-z)^(d+1) gives the numerator independently of Theorem 1.
The script compares this with the interval expansion for all 255 words
of lengths 0 to 7. It checks the sharp lower bound and its equality
criterion, the run-length identity, the binomial bounds and the signs
of all ordinary coefficients for the 642 unequal cuts in that range.

For lengths 1 to 7 it inverts the table on subsets of agreements and
checks nonnegativity, symmetry and the high-degree conclusion on all
127 coefficients of the multiaffine expansion, 84 of which are nonzero.
For lengths 1 to 5 it also enumerates extensions directly and checks
all 31 coefficients by descent set, 26 nonzero. One initial letter
suffices for these two tests since reflection preserves the counts.

For lengths 2 through 8 the program takes iterated differences directly
from ideal-chain counts. Every index is either fixed at zero, fixed at
one or differenced. There are 3,025 choices with a nonempty set of
differences, of which exactly 504 vanish. For each nonzero case it
checks the high degrees before translation and all positive degrees
after the shift in Theorem 5. It checks the three sharpness examples
in this range and the one-cut chain extension with 1, 2 or 3 extra
vertices. All sign tests use integer coefficients scaled by the
factorial of the dimension.

For RL and RR the checker separately enumerates all 8! permutations.
The counts are 12 and 14. The ascending ordinary coefficients of 8!
times the difference are 0, 4320, 12024, 13272, 7658, 2520, 476, 48, 2.
The linked Lean result in the note establishes the degree-eight
counterexample. The proofs for arbitrary lengths are in the note.
