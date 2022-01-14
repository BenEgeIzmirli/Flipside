from bitarray import bitarray
import struct
import Flipside.Types as Types

# TODO: add encoding option to String class

class Data(bitarray):
    def add(self, num, bits=None, endianness='big'):
        if type(num) == int:
            if num < 0:
                raise Exception("Only positive values can be appended to Data class")
            if bits == None:
                raise Exception("Must specify number of bits when adding an integer")
            if num >= 2 ** bits:
                raise Exception("The number {} cannot fit in {} bits.".format(num, bits))
            if endianness == 'big':
                self.extend(format(num, "0{}b".format(bits)))
            elif endianness == 'little':
                if bits is not None:
                    if bits%8:
                        raise Exception("Little endian doesn't make sense unless the integer has a multiple of 8 bits")
                    num_bytes = bits//8
                    for i in range(4):
                        if num_bytes == 2**i:
                            break
                    else:
                        raise Exception("Little endian doesn't make sense unless the number of bytes in the int is a power of 2")
                    le_bytes = struct.pack("<{}".format('B' if num_bytes == 1 else 'H' if num_bytes == 2 else
                                                        'L' if num_bytes == 4 else 'Q' if num_bytes == 8 else ''), num)
                    for b in le_bytes:
                        self.extend(format(int(b), "08b"))
            else:
                raise Exception(f"Endianness passed to Data.add must be one of ['big','little'], got {endianness}")
        elif type(num) == str:
            self.extend(num)
        elif type(num) == bytes:
            self.frombytes(num)
        elif isinstance(num, Data):
            # self.__add__(num)
            self.extend(num.to01())
        elif isinstance(num, Types.get_global_type("LazyClass")):
            val = num.value
            if type(val) == int:
                newbits = num.length
                if newbits is None:
                    raise Exception("The object [{}] does not have a bitlength.".format(repr(num)))
                if bits != None and newbits != bits:
                    raise Exception("Conflicting lengths - the .length attribute of the LazyClass object is not equal to the bits parameter passed to the Data.add method.")
                bits = newbits
                endianness = num._data.endianness
                if endianness is None:
                    self.add(val,bits)
                else:
                    self.add(val,bits,endianness=endianness)
            else:
                self.add(val,bits)
        elif num == None:
            pass
        else:
            raise NotImplementedError("No support for adding data from object of type {}".format(type(num)))

    def get_byte(self, ind):
        return self[ind * 8:ind * 8 + 8].to01()

    def __repr__(self):
        ret = "Data"
        bitnum = self.bitlength()
        bytenum = bitnum // 8
        if bytenum or bitnum:
            bytestr = "{} bytes".format(bytenum) if bytenum else ""
            bitstr = "{} bits".format(bitnum % 8) if bitnum % 8 else ""
            sizestr = ", ".join(filter(None, [bytestr, bitstr]))
            preview = []
            for i in range(8 if 8 < bytenum else bytenum):
                preview.append(int(self.get_byte(i), 2))
            preview = repr(bytes(preview))
            if bytenum > 8:
                preview += "..."
            ret += "({} {})".format(sizestr, preview)
        else:
            ret += "(0 bits)"
        return ret

    def display(self):
        printables = list(range(0x20, 0x7f))
        prologue_len = len("{:x}".format(len(self)))
        if prologue_len % 2:
            prologue_len += 1
        prologue = "0x{{:0{}x}}  ".format(prologue_len)
        s = " " * (len(prologue.format(0)) + 3)
        for i in range(16):
            s += "{:x}  ".format(i)
        s += "\n\n"

        def linefmt(num_bytes_on_line=16):
            ret = " {}  "
            ret += "{:02x} " * num_bytes_on_line
            ret += "   " * (16 - num_bytes_on_line)
            ret += "  {}\n"
            return ret

        mybytes = self.tobytes()
        for i in range(0, len(mybytes), 16):
            start = i
            end = i + 16
            if end >= len(mybytes):
                end = len(mybytes)
            thesebytes = [mybytes[i] for i in range(start, end)]
            epilogue = "".join([chr(int(b)) if int(b) in printables else '.' for b in thesebytes])
            s += linefmt(end - start).format(prologue.format(i), *thesebytes, epilogue)
        return s

    def byte_aligned(self):
        return len(self) // 8 == 0

    # These are necessary because the API for __len__ seems to change depending on how the bitarray was initialized.
    def bitlength(self):
        address, size, endianness, unused, allocated, readonly, imported, numexports = self.buffer_info()
        return 8*size-unused
        #return len(self.to01())

    def bytelength(self):
        address, size, endianness, unused, allocated, readonly, imported, numexports = self.buffer_info()
        return size

    def tobytes(self):
        self_copy = Data()
        self_copy.add("0"*((8-self.bitlength()%8)%8))
        self_copy.add(self[:])
        return bitarray.tobytes(self_copy)

    def align_to(self,bitcount,fillbit=0):
        extrabits = bitcount-(self.bitlength()%bitcount)
        if extrabits > 0:
            extra01 = "{{:{}<{}}}".format(fillbit,extrabits)
            self.extend(extra01.format(''))
    #
    # def __len__(self):
    #     return super().__len__()//8