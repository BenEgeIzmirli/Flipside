from random import random
import numpy as np

# This is a very specialized function that addresses the following problem:
# If there are N elements that potentially should be modified, and only one
# parameter exists to specify "how many" elements should be modified, what
# is the best way to choose how many elements to modify? In this case, the
# parameter is called the "strictness" (or S), and goes from -1 to 1, inclusive.
#
# The most obvious solution is to scale the strictness linearly to a
# percentage, and calculate that percentage of N and round to an integer.
# This poses the following problems:
#    - The same number of elements would be modified every time for a given
#      N and S. My ideal solution would modify a variable number of elements:
#         - for S=1, no elements would be modified
#         - for S=0, anywhere from 0 to N elements would be modified
#         - for S=-1, all N elements would be modified
#    - If N is small, this would result in 0 elements being modified frequently.
#      For instance, if N=5 and S=0.9, the percentage would come out to 0.05,
#      and rounding that to the nearest 0.20 yields 0 every time. I would rather
#      this situation yield a low probability that an element is modified.
#      Ideally, for low N, I would want S to linearly map to a probability that
#      the element will be modified - for instance, in a series of elements with
#      N=1 and S=0.9, each element should have a 0.05 chance of having been
#      modified.
#    - If N is large, this would result in a huge number of elements being
#      modified. I would prefer for S to behave more linearly in the extremes
#      of its range. The reasoning for this is that in most situations,
#      regardless of the size of the dataset in question, a single modification
#      could be enough to trigger a bug. For instance, let's say we have a
#      string of length N and S=0.95. Ideally, if N=5, this would result in only
#      one or two of the characters being modified, sometimes. If N=1000000, I
#      would still only want a few of the characters to be modified!!! Because,
#      for example, if Unicode breaks the parsing logic of this string, then a
#      few Unicode characters will be more than enough.
#
# Based on the points above, here is the solution I've designed:
#    - T(s) = -(s-1)/2, such that s=1 maps to 0 and s=-1 maps to 1.
#    - X(s) = tan(-s*pi/2), such that s=1 maps to -inf and s=-1 maps to inf.
#    - Choose two arbitrary constants S_ref and M_ref:
#       - S_ref represents the "reference value" of the strictness where
#         setting S=S_ref will always result in the same probability distribution
#         for the number of suggested modifications, for large N.
#       - M_ref represents the "reference number" of suggested modifications,
#         where setting S=S_ref will on average suggest M_ref modifications to
#         be made for large N.
#    - C = (M_ref*N)/(((1/T(S_ref))*M_ref-1)+N), such that N=1 maps to T(S_ref),
#      and N>>1 maps to M_ref.
#    - K = -ln((N/C)-1)/tan(-S_ref*pi/2), the solution to L(X(S_ref)) = C, where
#      L is the logistic curve defined below.
#    - L(x) = N/(1+exp(-x*K)).
#    - M = L(X(S)), which will form the mean for our probability distribution.
#      If S=S_ref, M will invariably be C. If S=1, M will be 0. If S=0, M=N/2.
#      If S=-1, M=N.
#    - P = M/N now represents the average probability that any given element
#      in this set of elements will be chosen for modification.

def ModificationProbability(num_elements,strictness,S_ref=0.9,M_ref=5):
    assert strictness >= -1 and strictness <= 1
    S = strictness
    N = num_elements
    if N == 0:
        return 0
    if S == 1.:
        return 0.
    if S == -1.:
        return 1.
    # optimize for the most common case
    if S_ref == 0.9 and M_ref == 5:
        C = 5*N/(19+N)
        K = np.log((N/C)-1)/6.313751514675041
    else:
        C = (M_ref*N)/(((1/-(S_ref-1)/2)*M_ref-1)+N)
        K = -np.log((N/C)-1)/np.tan(-S_ref*np.pi/2)
    return 1/(1+np.exp(-np.tan(-S*np.pi/2)*K))


def ModificationCount(num_elements,strictness,S_ref=0.9,M_ref=5):
    if num_elements == 0:
        return 0
    P = ModificationProbability(num_elements,strictness,S_ref,M_ref)
    if P == 0.:
        return 0
    if P == 1.:
        return num_elements
    return np.random.binomial(num_elements,P)

def ModificationIndices(num_elements,strictness,S_ref=0.9,M_ref=5):
    if num_elements == 0:
        return np.array([])
    count = ModificationCount(num_elements,strictness,S_ref,M_ref)
    indices = np.arange(num_elements)
    np.random.shuffle(indices)
    return indices[:count]

def Choose(items,weights=None):
    if isinstance(items,dict):
        itemdict = items
        items = np.array(list(itemdict.keys()))
        weights = np.array(list(itemdict.values()))
        weights /= sum(weights)
    return np.random.choice(items,p=weights)
