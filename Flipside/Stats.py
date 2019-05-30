from random import random
import numpy as np

# This function takes as input the size of an indexed set of elements,
# and a "strictness" parameter as specified in Config.py, which goes from
# -1 to 1 inclusive. It returns an array of indices that should be
# modified in your given situation.
def ModificationIndices(num_elements,strictness):
    if num_elements <= 0:
        return []
    # Let's set an arbitrary number here, so that if mangle_strictness
    # is 0.9, exactly 5 nodes will be modified. This way, high values of
    # mangle_strictness can affect a small number of nodes (regardless of
    # the total number of nodes), while lower values of mangle_strictness
    # can affect up to 100% of the nodes.

    # In this equation for exp, I've created an exponent such that, if
    # mangle_strictness is 0.9, then modify_num will be exactly 5, if there
    # are a decent number of nodes in the tree. If there is only one node,
    # modify_count will be 0.5. This way, modify_num will never be larger
    # than the number of nodes in the tree.
    modify_count = (10 * num_elements) / (18 + 2 * num_elements)
    exp = np.log(modify_count / num_elements) / np.log((-(0.9 - 1)) / 2)
    modify_cap = num_elements * ((-(strictness - 1)) / 2) ** exp
    modify_num = int(round(random() * modify_cap))
    indices = np.arange(num_elements)
    np.random.shuffle(indices)
    return indices[:modify_num]


def Choose(items,weights=None):
    if isinstance(items,dict):
        itemdict = items
        items = np.array(list(itemdict.keys()))
        weights = np.array(list(itemdict.values()))
        weights /= sum(weights)
    return np.random.choice(items,p=weights)
