import random
import numpy as np

def num_to_bitstr(unsigned long num, int bits=-1, str endian="big"):
    cdef char bitstr[65]
    cdef int i
    cdef str ret
    cdef int startind
    cdef unsigned int bitnum
    cdef char ok_bitnums[4]
    ok_bitnums[0] = 8
    ok_bitnums[1] = 16
    ok_bitnums[2] = 32
    ok_bitnums[3] = 64
    
    if bits > 64:
        raise Exception("num_to_bitstr can only convert 8, 16, 32, and 64 bit integers to binary strings")
    if bits == -1:
        i = 0
        while i<4:
            bitnum = ok_bitnums[i]
            if num < 2**bitnum:
                break
            i += 1
    else:
        if not bits==8 and not bits==16 and not bits==32 and not bits==64:
            raise Exception("invalid bitnum for converting to binary string")
        bitnum = bits
    if num >= 2**bitnum:
        raise Exception("can't represent {} in {} bits",num,bitnum)
    
    startind = 64-bitnum
    for i in range(63,startind-1,-1):
        bitstr[i] = 0x31 if (num>>i)&1 else 0x30 # ascii: 0x31='1', 0x30='0'
    bitstr[64] = 0
    ret = bitstr[startind]
    
    if endian == "little":
        ret = convert_to_le(ret)
    
    return ret

def convert_to_le(be_binstr):
    assert len(be_binstr) in [16,32,64] # LE only has meaning in the context of 16-, 32-, or 64-bit words
    ret = ""
    for i in range((len(be_binstr)//8)-1,-1,-1):
        ret += be_binstr[i*8:i*8+8]
    return ret

def random_from_weighted_dict(d):
    dart = random.random()*sum(d.values())
    for item,weight in d.items():
        assert weight >= 0.
        if dart < weight:
            return item
        dart -= weight
    raise Exception("NaN encoutered")

def determine_bytecount(value):
    if value != None:
        if value >= 256:
            return int(np.ceil(np.log2(value+1)/8))
        else:
            return 1
    else:
        return 1 # why not

class DependencyError(Exception):
    pass
