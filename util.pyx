import random
import numpy as np
from libc.stdint cimport *

def num_to_bitstr(uint64_t num, int32_t bits=-1, str endian="big"):
    cdef uint8_t bitstr[65]
    cdef int32_t i
    cdef int32_t startind
    cdef uint32_t bitnum
    cdef char ok_bitnums[4]
    ok_bitnums[0] = 8
    ok_bitnums[1] = 16
    ok_bitnums[2] = 32
    ok_bitnums[3] = 64
    
    if bits > 64:
        raise Exception("num_to_bitstr can only convert 8, 16, 32, and 64 bit integers to binary strings (got {})".format(bits))
    if bits == -1:
        i = 0
        while i<4:
            bitnum = ok_bitnums[i]
            if num < 2**bitnum:
                break
            i += 1
    else:
        if endian == "little":
            if not bits==8 and not bits==16 and not bits==32 and not bits==64:
                raise Exception("invalid bitnum for converting to little-endian binary string (got {})".format(bits))
        bitnum = bits
    
    cdef uint64_t bitmask
    if bitnum == 64:
        bitmask = -1
    else:
        bitmask = 1
        bitmask <<= bitnum
        bitmask -= 1
    
    if num - (num & bitmask):
        raise Exception("can't represent {} in {} bits",num,bitnum)
    
    startind = 64-bitnum
    for i in range(63,startind-1,-1):
        bitstr[i] = 0x31 if (num>>i)&1 else 0x30 # ascii: 0x31='1', 0x30='0'
    bitstr[64] = 0
    
    cdef uint8_t* ret = bitstr+startind
    if endian == "little":
        convert_to_le_inplace(ret)
    
    ret2 = ['0' for i in range(64-startind)]
    
    i = 0
    while ret[i]:
        ret2[i] = chr(ret[i])
        i += 1
    
    return "".join(ret2)

def convert_to_le_inplace(uint8_t* be_binstr):
    cdef int32_t ct,be_index,le_index,bit
    cdef uint8_t swap[64]
    ct = 0
    while be_binstr[ct]:
        if be_binstr[ct] != 0x31 and be_binstr[ct] != 0x30:
            raise Exception("what kind of string are you passing me exactly??")
        if ct > 64:
            raise Exception("This binary string is way too long for me.")
        ct += 1
    be_index = (ct//8)-1
    le_index = 0
    while be_index >= 0:
        bit = 0
        while bit < 8:
            swap[8*le_index+bit] = be_binstr[8*be_index+bit]
            bit += 1
        be_index -= 1
        le_index += 1
    bit = 0
    while bit < ct:
        be_binstr[bit] = swap[bit]
        bit += 1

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
