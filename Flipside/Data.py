from bitarray import bitarray
import Flipside.Types as Types

# TODO: add encoding option to String class

class Data(bitarray):
    def add(self, num, bits=None):
        if type(num) == int:
            if num < 0:
                raise Exception("Only positive values can be appended to Data class")
            if bits == None:
                raise Exception("Must specify number of bits when adding an integer")
            if num >= 2 ** bits:
                raise Exception("The number {} cannot fit in {} bits.".format(num, bits))
            self.extend(format(num, "0{}b".format(bits)))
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
            self.add(val,bits)
        elif num == None:
            pass
        else:
            raise NotImplementedError("No support for adding data from object of type {}".format(type(num)))

    def get_byte(self, ind):
        return self[ind * 8:ind * 8 + 8].to01()

    def __repr__(self):
        ret = "Data"
        bitnum = self.length()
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
        address, size, endianness, unused, allocated = self.buffer_info()
        return 8*size-unused
        #return len(self.to01())
    def bytelength(self):
        address, size, endianness, unused, allocated = self.buffer_info()
        return size

    def align_to(self,bitcount,fillbit=0):
        extrabits = bitcount-(self.bitlength()%bitcount)
        if extrabits > 0:
            extra01 = "{{:{}<{}}}".format(fillbit,extrabits)
            self.extend(extra01.format(''))
    #
    # def __len__(self):
    #     return super().__len__()//8