from bitarray import bitarray
import Flipside.util.Exceptions as Exceptions
import Flipside.util.Types as Types

# TODO: add encoding option to String class

class Data(bitarray):
    def add(self, num, bits=None):
        if isinstance(num, int):
            if num < 0:
                raise Exceptions.Data.InvalidIntegerException("Only positive values can be appended to Data class")
            if bits == None:
                raise Exceptions.Data.InvalidBitnumException("Must specify number of bits when adding an integer")
            if num >= 2 ** bits:
                raise Exceptions.Data.InvalidBitnumException(f"The number {num} cannot fit in {bits} bits.")
            self.extend(format(num, f"0{bits}b"))
        elif isinstance(num, str):
            self.extend(num)
        elif isinstance(num, bytes):
            self.frombytes(num)
        # For the following two cases, even though static analysis highlights this, it actually works, because the C
        # implementation of bitarray interprets any += operation as changing the object's value, regardless of whether
        # or not the object reference is a local variable.
        elif isinstance(num, Data):
            self += num
        elif Types.instancecheck(num, "LazyContainer"):
            self += num.give_dataobj()
        elif num == None:
            pass
        else:
            raise NotImplementedError("No support for adding data from object of type {}".format(type(num)))

    def get_byte(self, ind):
        return self[ind * 8:ind * 8 + 8].to01()

    max_preview_size = 8
    def __repr__(self):
        ret = "Data"
        bitnum = self.length()
        bytenum = bitnum // 8
        if bytenum or bitnum:
            bytestr = "{} bytes".format(bytenum) if bytenum else ""
            bitstr = "{} bits".format(bitnum % 8) if bitnum % 8 else ""
            sizestr = ", ".join(filter(None, [bytestr, bitstr]))
            preview = []
            for i in range(self.max_preview_size if self.max_preview_size < bytenum else bytenum):
                preview.append(int(self.get_byte(i), 2))
            preview = repr(bytes(preview)) if len(preview) else ""
            if bytenum > 8:
                preview += "..."
            else:
                if bitnum % 8:
                    if preview:
                        preview += "+b{}".format(self[-(bitnum % 8):].to01())
                    else:
                        preview = "b{}".format(self[-(bitnum % 8):].to01())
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

    def to_int(self):
        return int(self.to01(),2)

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