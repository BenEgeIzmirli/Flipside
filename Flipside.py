import random
import sys
import traceback
import re
from string import ascii_letters
import numpy as np
from scipy.stats import beta
from functools import partial
import logging
from types import MappingProxyType
from collections import deque
from inspect import getsource
logging.basicConfig(format='')
import matplotlib.pyplot as plt
import __main__
#get_ipython().run_line_magic('matplotlib', 'inline')

def num_to_bitstr(num,bits=None,endian="big"):
    if bits == None:
        if num >= 256:
            bits = int(np.ceil(np.log2(num+1)/8))*8
        else:
            bits = 8
    if num >= 2**bits:
        raise Exception("can't represent {} in {} bits",num,bits)
    bitstr = format(num,"b")
    bitstr = "0"*(bits-len(bitstr)) + bitstr
    if endian == "little":
        bitstr = convert_to_le(bitstr)
    return bitstr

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

class PolicyMeta(type):
    policymap = {}
    
    def __new__(mcs, name, bases, attrs):
        mcs.enumerate_policy_definitions(name,bases,attrs)
        return super().__new__(mcs, name, bases, attrs)
    
    @classmethod
    def enumerate_policy_definitions(mcs,name,bases,attrs):
        for k in attrs.keys():
            if k[:7] == "Policy_":
                if name not in mcs.policymap:
                    mcs.policymap[name] = {}
                if k[7:] not in mcs.policymap[name]:
                    mcs.policymap[name][k[7:]] = []
                mcs.policymap[name][k[7:]].append(attrs[k])

class ClassAttrs(type):
    pass
#     logger = None
#     history = None
#     searchstr = None
#     search_found_depth = None
#     suppress_tracer_errors = None
#     depth = 0
#     last_success_depth = 0
#     last_depth = -1

class TracerMetaMeta(type):
    clsattrs = ClassAttrs
    def __getattr__(mcs,name):
        try:
            return type.__getattribute__(mcs,name)
        except AttributeError:
            try:
                return getattr(type.__getattribute__(mcs,"clsattrs"),name)
            except AttributeError:
                raise
    
    def __setattr__(mcs,name,value):
        if name in dir(mcs.clsattrs):
            type.__setattr__(mcs.clsattrs,name,value)
        else:
            type.__setattr__(mcs,name,value)

class TracerMeta(type,metaclass=TracerMetaMeta):
    def __new__(mcs, name, bases, attrs):
        if "__init__" not in attrs:
            attrs["__init__"] = object.__init__ if not len(bases) else bases[0].__init__
        attrs["__init__"] = mcs.mark_init(attrs["__init__"])
        return super().__new__(mcs,name,bases,attrs)
    
    def __init__(mcs, name, bases, namespace):
        super().__init__(name, bases, namespace)
        ignore = set()
        if "tracer_ignore" in namespace.items():
            for ignorefunc_name in namespace["tracer_ignore"]:
                ignore.add(ignorefunc_name)
        for base in bases:
            if "tracer_ignore" in base.__dict__.keys():
                for ignorefunc_name in base.__dict__["tracer_ignore"]:
                    ignore.add(ignorefunc_name)
        for name,value in namespace.items():
            if name in ignore:
                continue
#             if isinstance(value, staticmethod):
#                 setattr(mcs,name,staticmethod(mcs.call_trace(value)))
#             elif isinstance(value, classmethod):
#                 setattr(mcs,name,classmethod(mcs.call_trace(value)))
#             elif callable(value):
#                 setattr(mcs,name,mcs.call_trace(value))
            if callable(value) or isinstance(value, staticmethod) or isinstance(value, classmethod):
#                 if name == "__init__":
#                     setattr(mcs,name,mcs.call_trace(mcs.mark_init(value)))
#                 else:
#                     setattr(mcs,name,mcs.call_trace(value))
                setattr(mcs,name,mcs.call_trace(value))
    
    @staticmethod
    def mark_init(initfunc):
        if hasattr(initfunc,"__func__"):
            initfunc = initfunc.__func__
        def __init__(self,*args,**kwargs):
            if isinstance(initfunc,type):
                args = list(args)[1:]
            initfunc(self,*args,**kwargs)
            object.__setattr__(self,"__initialized__",True)
        return __init__
    
    @classmethod
    def log(mcs,s,cut=None):
        if s == " [...] ":
            print(s)
            return
        depth = mcs.count_line_depth(s)
        if cut != None:
            s = "| ... " + s[(cut-1)*2:]
#         if mcs.last_depth not in [depth-1,depth+1]:
#             print(mcs.history)
#             print(s)
#             raise Exception("asdlfkj")
        mcs.last_depth = depth
        if mcs.history == None:
            if mcs.searchstr != None:
                if mcs.search_found_depth == None:
                    if re.search(mcs.searchstr,s):#mcs.searchstr in s:
                        mcs.search_found_depth = depth
                        print(" [...] ")
                        print(s)
                        return
                    else:
                        return
                if depth <= mcs.search_found_depth:
                    mcs.search_found_depth = None
                    return mcs.log(s)
            print(s)
            return
        mcs.history.append(s)
    
    @staticmethod
    def count_line_depth(line):
        depth = 0
        for i in range(0,len(line),2):
            if line[i] == "|":
                depth += 1
            else:
                break
        return depth
    
    @classmethod
    def flush(mcs):
        if mcs.history == None:
            return
        maxlen = mcs.history.maxlen
        history = [s for s in mcs.history]
        mcs.history = None
        depths = []
        for s in history[:-mcs.last_success_depth]:
            depths.append(mcs.count_line_depth(s))
        if len(history) == maxlen and not mcs.searchstr:
            mcs.log(" [...] ")
        if depths:
            if min(depths) > 6:
                for s in history[:-(min(depths)-1)]:
                    mcs.log(s,cut=min(depths))
                    #mcs.log("| ... " + s[(min(depths)-1)*2:])
                mcs.log(" [...] ")
            else:
                for s in history:
                    mcs.log(s)
        else:
            mcs.log("No callback history to show.")
        mcs.history = deque(maxlen=maxlen)
    
    @classmethod
    def call_trace(mcs, f):
        if hasattr(f,"__tracer_ignore__"):
            return f
        
        def tracer_wrapper(self,*args, **kwargs):
            def getself(name):
                return object.__getattribute__(self,name)
            def setself(name,value):
                return object.__setattr__(self,name,value)
            cls = getself("__class__")
            def set_ignore_flag(newval):
                if not isinstance(cls,type):
                    setself("__ignore_tracer_wrappers__",newval)
            def get_ignore_flag():
                if not isinstance(cls,type):
                    if "__ignore_tracer_wrappers__" not in getself("__dir__")():
                        setself("__ignore_tracer_wrappers__",False)
                    return getself("__ignore_tracer_wrappers__")
                return None
            def tracer_run(func,*args,**kwargs):
                set_ignore_flag(False)
                if isinstance(func, type):
                    args = list(args)[1:]
                mcs.depth += 1
                try:
                    ret = func(*args,**kwargs)
                except:
                    raise
                finally:
                    mcs.depth -= 1
                return ret
            
            if isinstance(f, staticmethod):
                func = f.__func__
            elif isinstance(f, classmethod):
                args = [cls]+list(args)
                func = f.__func__
            else:
                args = [self]+list(args)
                func = f
            #print(func.__name__)
            if get_ignore_flag(): # or mcs.logger == None: # or not hasattr(self,"__initialized__"):
                #print("ignoring {}".format(func.__name__))
                return tracer_run(func,*args,**kwargs)
            set_ignore_flag(True)
            
            def to_str(obj):
                if not hasattr(obj,"__dict__"):
                    quote = "\"" if type(obj) == str else ""
                    return "{}{}{}".format(quote,str(obj),quote)
                return "<"+obj.__class__.__name__+">"
            
            logstr = "| "*mcs.depth
            logstr += cls.__name__+"."+func.__name__
            argstr = []
            for arg in args[1:]:
                argstr.append(to_str(arg))
            argstr = ",".join(argstr)
            kwargstr = []
            for k,v in kwargs.items():
                kwargstr.append("{}={}".format(k,to_str(v)))
            kwargstr = ",".join(kwargstr)
            logstr += "({})".format(",".join(filter(None,[argstr,kwargstr])))
            mcs.log(logstr)
            try:
                result = tracer_run(func,*args, **kwargs)
                mcs.last_success_depth = mcs.depth
                mcs.depth += 1
                try:
                    mcs.log("| "*mcs.depth + "RETURN: {}".format(result))
                except AttributeError:
                    err = None
                    try:
                        initialized = getself("__initialized__")
                    except AttributeError as ex:
                        err = ex
                    if not err:
                        raise
                    else:
                        mcs.log("| "*mcs.depth + "AttributeError [__repr__ uses attributes set in __init__, which hasn't been run yet]")
                finally:
                    mcs.depth -= 1
            except Exception as e:
                ex,exstr,tb = sys.exc_info()
                errstr = ex.__name__
                if len(str(ex)):
                    errstr += ": \"{}\"".format(exstr)
                mcs.log("| "*(mcs.depth+1) + errstr)
                if mcs.depth == 1:
                    mcs.flush()
                if mcs.depth > 1:
                    raise
                else:
                    if mcs.suppress_tracer_errors:
                        prev = None
                        tb_orig = None
                        for frame in traceback.walk_tb(tb):
                            if frame[0].f_code.co_name not in ["tracer_wrapper","tracer_run"]:
                                if prev == None:
                                    prev = tb
                                    tb_orig = tb
                                else:
                                    prev.tb_next = tb
                                    prev = tb
                            tb = tb.tb_next
                        raise e.with_traceback(tb_orig)#ex(exstr).with_traceback(None)
                    else:
                        raise
            return result
        ret = tracer_wrapper
        ret.__tracer_func__ = f
        return ret

def tracer_ignore(func,*args,**kwargs):
    func.__tracer_ignore__ = True
    return func

class PolicyTracerMeta(TracerMeta,PolicyMeta):
    pass

def configure_tracer(enable=False,history_length=100,quiet=True,searchstr=None,suppress_tracer_errors=True):
    global PolicyTracer
    
    ClassAttrs.logger = None
    ClassAttrs.history = None
    ClassAttrs.searchstr = None
    ClassAttrs.search_found_depth = None
    ClassAttrs.suppress_tracer_errors = None
    ClassAttrs.depth = 0
    ClassAttrs.last_success_depth = 0
    ClassAttrs.last_depth = -1
    
    if TracerMeta.logger == None:
        TracerMeta.logger = logging.getLogger("tracer")
    if not quiet:
        TracerMeta.logger.setLevel(5)
    if history_length != None:
        TracerMeta.history = deque(maxlen=history_length)
    else:
        TracerMeta.history = None
    TracerMeta.suppress_tracer_errors = suppress_tracer_errors
    TracerMeta.searchstr = searchstr
    if enable:
        class PolicyTracer(metaclass=PolicyTracerMeta):
            pass
    else:
        class PolicyTracer(object):
            pass
configure_tracer()


class Data(PolicyTracer):
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.data = np.zeros((1,8),int)
        self.byte_ind = 0
        self.bit_ind = 0
    
    def add(self,num,bits=None,endian="big",wordsize=32):
        if type(num) == int:
            if num < 0:
                raise Exception("Only positive values can be appended to Data class")
            bitstr = num_to_bitstr(num,bits,endian)
        elif type(num) == str:
            bitstr = num
        elif type(num) == bytes:
            if endian == "little":
                if len(num) not in [2,4,8]:
                    raise Exception("Little endian has no meaning in the context of a word size of {}".format(len(num)))
                val = 0
                for b in num:
                    val <<= 8
                    val += int(b)
                self.add(num_to_bitstr(val,len(num)*8,endian))
            else:
                for b in num:
                    self.add(int(b),bits=8)
            return
        elif isinstance(num,DataClass):
            if num.dtype == int:
                self.add(num_to_bitstr(num.v,num.bitnum,endian))
                return
            elif num.dtype == str:
                for c in num.v:
                    self.add(ord(c),bits=8)
                return
            elif num.dtype == None:
                return
            elif num.dtype == Data:
                self.add(bytes(num))
                return
            else:
                raise NotImplementedError("No support for adding data from enum of dtype {}".format(num.dtype))
        elif isinstance(num,Data):
            i = 0
            while True:
                try:
                    bitstr = num.get_byte(i)
                except:
                    break
                self.add(bitstr)
                i += 1
            return
        else:
            raise NotImplementedError("No support for adding data from object of type {}".format(type(num)))
        for bit in bitstr:
            self.data[self.byte_ind,self.bit_ind] = int(bit)
            self.bit_ind += 1
            if self.bit_ind == 8:
                self.bit_ind = 0
                self.byte_ind += 1
                if len(self.data) == self.byte_ind:
                    self.data = np.append(self.data,np.zeros((len(self.data),8),int),axis=0)
    
    def __add__(self,other):
        self.add(other)
    
    def random_bytes(self,num_bytes):
        return self.random_bits(num_bytes*8)
            
    def random_bits(self,num_bits):
        while num_bits > 64:
            self.add(num_to_bitstr(random.randint(0,2**64-1),64))
            num_bits -= 64
        self.add(num_to_bitstr(random.randint(0,2**num_bits-1),num_bits))
        return self
    
    def get_byte(self,ind):
        if ind > self.byte_ind:
            raise Exception("That byte has not been filled in yet")
        elif ind == self.byte_ind:
            if not self.bit_ind:
                raise Exception("That byte has not been filled in yet")
            ret = ""
            for i in range(self.bit_ind):
                ret += str(self.data[ind][i])
            return ret
        return "".join(list(map(lambda x: str(x), self.data[ind])))
    
    def __getitem__(self,key,endian="big"):
        if type(key) == int:
            if key >= self.num_bits():
                raise Exception("trying to access a bit that has not been set yet")
            return str(self.data[key//8,key%8])
        elif type(key) == slice:
            start,stop = key.start,key.stop
            if start == None:
                start = 0
            if stop == None:
                stop == None
            if start < 0 or stop < 0:
                raise Exception("negative indices not yet supported")
            assert start < stop
            assert stop <= self.num_bits()
            assert key.step == None
            ret = ""
            byte = start//8
            while byte*8 < stop:
                ret += self.get_byte(byte)
                byte += 1
            ret = ret[start%8:]
            #ret = ret[:-(8-((stop-1)%8+1))]
            # need to put in ending bits if stop is non-byte-aligned
            if endian == "little":
                return convert_to_le(ret)
            return ret
        else:
            raise Exception("couldn't index Data object by type {}".format(type(key)))
    
    def __setitem__(self,key,value,endian="big"):
        if type(key) == int:
            assert value in [0,1]
            if key >= self.num_bits():
                raise Exception("trying to access a bit that has not been set yet")
            self.data[key//8,key%8] = value
        elif type(key) == slice:
            start,stop = key.start,key.stop
            if start == None:
                start = 0
            if stop == None:
                stop == None
            if type(value) != str:
                raise Exception("expected bitstring for value, got {}".format(type(value)))
            if start < 0 or stop < 0:
                raise Exception("negative indices not yet supported")
            assert start < stop
            assert stop <= self.num_bits()
            assert key.step == None
            assert stop-start == len(value)
            
            if endian == "little":
                value = convert_to_le(value)
            for i in range(len(value)):
                self[key.start+i] = int(value[i])
        else:
            raise Exception("couldn't index Data object by type {}".format(type(key)))
    
    def __iter__(self):
        for i in range(self.byte_ind):
            yield int(self.get_byte(i),2)
    
    def __repr__(self):
        ret = "Data"
        bytenum = self.num_bits()//8
        bitnum = self.num_bits()
        if bytenum or bitnum:
            bytestr = "{} bytes".format(bytenum) if bytenum else ""
            bitstr = "{} bits".format(bitnum%8) if bitnum%8 else ""
            sizestr = ",".join(filter(None,[bytestr,bitstr]))
            preview = []
            for i in range(8 if 8 < bytenum else bytenum):
                preview.append(int(self.get_byte(i),2))
            preview = repr(bytes(preview))
            if bytenum > 8:
                preview += "..."
            ret += "({}, {})".format(sizestr,preview)
        return ret
    
    def __list__(self):
        return [e for e in self]
    
    def __bytes__(self):
        return bytes(list(self))
    
    def __len__(self):
        return self.num_bits()//8
    
    def display(self):
#         printables = set([48,49,50,51,52,53,54,55,56,57,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,58,59,63,64,91,92,93,94,95,96,123,123,124,125,125,126,32])
        printables = list(range(0x20,0x7f))
        prologue_len = len("{:x}".format(self.num_bits()))
        if prologue_len%2:
            prologue_len += 1
        prologue = "0x{{:0{}x}}  ".format(prologue_len)
        s = " "*(len(prologue.format(0))+1)
        for i in range(16):
            s += "{:x}  ".format(i)
        s += "\n"
        asc = ""
        for i in range(self.byte_ind):
            if not i%16:
                s += "   " + asc
                s += "\n"+prologue.format(i)
                asc = ""
            val = int(self.get_byte(i),2)
            s += "{:02x} ".format(val)
            if val in printables:
                asc += chr(val)
            else:
                asc += "."
        if self.bit_ind:
            i += 1
            if not i%16:
                s += "\n"+prologue.format(i)
            s += "XX"
        if not i%16:
            s += "   "
            i += 1
        while i%16:
            s += "   "
            i += 1
        s += asc
        return s
    
    def num_bits(self):
        return 8 * self.byte_ind + self.bit_ind
    
    def byte_aligned(self):
        return self.bit_ind == 0
    
    def word_aligned(self):
        return self.byte_ind == 0 and self.bit_ind == 0
    
    def test(self):
        d = Data()
        for i in range(100):
            if d.byte_aligned():
                d.add(0xdeadbeef,[32,64][random.randint(0,1)],["little","big"][random.randint(0,1)])
            bits = random.randint(1,32)
            d.add(random.randint(0,2**bits-1),bits)
        d[4:36] = num_to_bitstr(0xcafe,32)
        print(d)
        print(d[0:8]+" "+d[8:16]+" "+d[16:24]+" "+d[24:32])

class DataClass(PolicyTracer):
    def __init__(self):
        self.dependencies = set()
        self.attributes = {}
        self.ops = []
        self.dtype = None
        self.v = None
        self.owner = None
        self.solidified = False
    
    def __setattr__(self,*args):
        return super().__setattr__(*args)
    
    def Policy_v(self,newval):
        assert (self.v==None) or (newval==None)
    def Policy_owner(self,newval):
        assert isinstance(newval,Region)
    
    def assert_solidifiable(self,stack=[]):
        def error():
            for d in stack[stack.index(self):]:
                if d.owner != None:
                    namechain.append(d.owner.name())
                else:
                    namechain.append(str(d))
            raise AssertionError("Cannot resolve cyclic dependencies: {}".format(" -> ".join(namechain)))
        if self in stack:
            stack.append(self)
            namechain = []
            error()
        for dep in self.dependencies:
            if dep.solidified:
                continue
            if dep in stack:
                stack.append(self)
                stack.append(dep)
                error()
            stack.append(self)
            dep.assert_solidifiable(stack)
            stack.pop()
    
    def declare_dependency(self,dep):
        if isinstance(dep,DataClass) or isinstance(dep,Region):
            self.dependencies.add(dep)
    
    def solidify_dependencies(self):
        ret = True
        for dep in self.dependencies:
            if dep.solidified:
                continue
            try:
                dep.solidify()
            except DependencyError:
                ret = False
        return ret
    
    def set_attribute(self,name,value):
        self.declare_dependency(value)
        self.attributes[name] = value
        
    def get_attribute(self,name):
        return self.attributes[name]
    
    def value(self):
        raise NotImplementedError()
    
    def solidify(self):
        if self.dtype == None:
            self.dtype = self.datatype()
        if not self.solidify_dependencies():
            raise DependencyError()
        if self.v != None:
            return
        self.v = self.value()
        for opname,*args in self.ops:
            for i in range(len(args)):
                if isinstance(args[i],DataClass):
                    args[i] = args[i].v
            self.v = getattr(self.v,opname)(*args)
        self.solidified = True
    
    def liquefy(self):
        if self.solidified == False:
            return
        self.v = None
        self.solidified = False
        for dep in self.dependencies:
            dep.liquefy()
    
#     def __add__(self,*args):
#         for arg in args:
#             self.declare_dependency(arg)
#         self.ops.append([__add__,*args])
#         return self
    
    def datatype(self):
        raise NotImplementedError()
for op in ["__add__","__mul__"]:
    exec("""
def {0}(self,*args):
    for arg in args:
        self.declare_dependency(arg)
    self.ops.append(["{0}",*args])
    return self
setattr(DataClass,\"{0}\",{0})
del {0}""".format(op))

class Value(DataClass):
    def __init__(self,lower,upper,bitnum,strict=1.0,lean=0.,extremophilia=1.,endian="big"):
        DataClass.__init__(self)
        self.set_attribute("_lower",lower)
        self.set_attribute("_upper",upper)
        self.set_attribute("_bitnum",bitnum)
        
        self.lower = None
        self.upper = None
        self.bitnum = None
        
        assert endian in ["big","little"]
        self.endian = endian
        
        self.set_metaparameters(strict,lean,extremophilia)
    
    def set_metaparameters(self,strict,lean,extremophilia):
        self.strict = strict
        assert strict >= -1. and strict <= 1.
        
        self.lean = lean
        
        assert extremophilia >= 0.
        self.extremophilia = extremophilia
        
        self.pdf_map = None
    
    def Policy_v(self,newval):
        if newval != None:
            assert self.bitnum != None
            assert newval < 2**self.bitnum
    def Policy_strict(self,newval):
        assert newval >= -1. and newval <= 1.
    def Policy_extremophilia(self,newval):
        assert newval >= 0
    
    def datatype(self):
        return int
    
    def sanitize_bounds(self):
        if self.lower == None:
            self.lower = 0
        if self.upper == None:
            if self.bitnum == None:
                raise Exception("either upper or bitnum must be specified")
            self.upper = 2**self.bitnum-1
        
        assert type(self.lower) == type(self.upper) == int
        assert self.lower <= self.upper
        assert self.lower >= 0
        
        if self.bitnum == None:
            self.bitnum = determine_bytecount(self.upper)*8
        else:
            assert 2**self.bitnum > self.upper
    
    def __repr__(self):
        if self.v == None:
            return "Value({},{},{})".format(self.get_attribute("_lower"),self.get_attribute("_upper"),self.get_attribute("_bitnum"))
        return str(self.v)
    
    def sanitize_attribute(self,attr):
        if type(attr) != int:
            if isinstance(attr,Region):
                attr = attr.data.v
            elif isinstance(attr,DataClass):
                attr = attr.v
        return attr
    
    def refresh_bounds(self):
        self.lower = self.sanitize_attribute(self.get_attribute("_lower"))
        self.upper = self.sanitize_attribute(self.get_attribute("_upper"))
        self.bitnum = self.sanitize_attribute(self.get_attribute("_bitnum"))
        self.sanitize_bounds()
    
    def solidify(self):
        DataClass.solidify(self)
        self.refresh_bounds()
        if self.v >= 2**self.bitnum:
            raise Exception("Final number does not fit in the number of bits contained by this Value object.")
        if self.v < 0:
            raise Exception("Final number is negative.")
    
    def liquefy(self):
        self.lower = None
        self.upper = None
        self.bitnum = None
        DataClass.liquefy(self)
    
    def value(self):
        if None in [self.lower,self.upper,self.bitnum]:
            self.refresh_bounds()
        if self.pdf_map == None:
            self.pdf_map = {}
            for name in dir(self):
                if name[:4] == "PDF_":
                    cls = getattr(self,name)(self)
                    self.pdf_map[cls] = cls.category_weight()*cls.weight()
        ret = random_from_weighted_dict(self.pdf_map).rand()
        return ret
    
    class PDF:
        def __init__(self,value):
            assert isinstance(value,Value)
            self.value = value

        def weight(self):
            return 1.

        def ruly(self):
            return (self.value.strict+1)/2

        def unruly(self):
            return 1.-(self.value.strict+1)/2

        def rand(self):
            raise NotImplemented()

        def category_weight(self):
            raise NotImplemented()

    def beta_coefficients(self):
        a = b = 1. - np.arctan(self.extremophilia)/(np.pi/2)
        if self.lean > 0:
            a += abs(self.lean)
        else:
            b += abs(self.lean)
        return (a,b)
    
    def randint(self,lower=None,upper=None):
        if lower == None:
            lower = self.lower
        if upper == None:
            upper = self.upper
        
        ret = int(random.betavariate(*self.beta_coefficients())*(upper-lower+1)) + lower
        return ret
    
    class Constants(PDF):
        def category_weight(self):
            return 1.
        def weight(self):
            val = self.rand()
            if val >= 0 and val < self.value.lower:
                start = 0
                end = self.value.lower
                ret = self.unruly()
            elif val >= self.value.lower and val <= self.value.upper:
                start = self.value.lower
                end = self.value.upper
                ret = self.ruly()
            else:
                start = self.value.upper
                end = 2**self.value.bitnum-1
                ret = self.unruly()
            if start == end:
                return 0.
            ret *= beta.pdf(np.clip((val-start)/(end-start),0.001,0.999),*self.value.beta_coefficients())
            if ret != ret:
                return 0
            return ret
    
    class Dynamics(PDF):
        def category_weight(self):
            return 10.
    
    class PDF_random_ruly(Dynamics):
        def rand(self):
            return self.value.randint()
        def weight(self):
            return self.ruly()
    
    class PDF_random_unruly(Dynamics):
        def rand(self):
            # because of weight() below, we are guaranteed that
            # there are integers between 0 and 2**self.value.bitnum-1
            # that do not fall between self.value.lower and self.value.upper.
            total_range = (self.value.lower-1) + ((2**self.value.bitnum-1)-self.value.upper)
            ret = self.value.randint(0,total_range)
            if ret >= self.value.lower:
                ret += self.value.upper+1
            return ret
        def weight(self):
            if self.value.lower == 0 and self.value.upper == 2**self.value.bitnum-1:
                return 0.
            return self.unruly()
    
    class PDF_signed_min(Constants):
        def rand(self):
            return 2**(self.value.bitnum-1)
        
    class PDF_signed_max(Constants):
        def rand(self):
            return 2**(self.value.bitnum-1)-1
#         def weight(self):
#             ret = 2**(self.value.bitnum-1)-1
#             if ret >= self.value.lower and ret <= self.value.upper:
#                 return self.ruly()
#             return self.unruly()

    def test(self):
        vals = []
        for i in range(10000):
            vals.append(self.value())
        ax = plt.figure()
        plt.hist(vals,[i for i in range(257)])
        #plt.yscale("log", nonposy='clip')
        plt.show()

class Enum(DataClass):
    #@tracer_ignore
    def __new__(cls,*regionlist,bitnum=None,weights=None):
        one_region = False
        one_nonregion = False
        for item in regionlist:
            if type(item) == PolicyTracerMeta:
                one_region = True
            else:
                one_nonregion = True
        if one_region and one_nonregion:
            raise Exception("No mixing of Region types and other types in Enum")
        if not one_region and not one_nonregion:
            raise Exception("No elements in this Enum.")
        if not one_region:
            return DataClass.__new__(cls)
        weight_dict = {}
        for i in range(len(regionlist)):
            if weights != None:
                weight_dict[i] = weights[i]
            else:
                weight_dict[i] = 1
        return regionlist[random_from_weighted_dict(weight_dict)]
    
    def __init__(self,*items,bitnum=None,weights=None):
        DataClass.__init__(self)
        if not len(items):
            raise Exception("No elements in this Enum.")
        if len(items) == 1 and type(items[0]) in (list,tuple):
            items = items[0]
        if weights == None:
            weights = [1. for item in items]
        else:
            assert type(weights) == list
            assert len(items) == len(weights)
        self.weights = weights
        self.bitnum = bitnum
        
        self.items = []
        for i in range(len(items)):
            self.set_attribute("item{}".format(i),items[i])
            self.items.append(self.get_attribute("item{}".format(i)))
    
    def value(self):
        if len(self.items) == 1:
            ret = self.items[0]
        else:
            weight_dict = {}
            for i in range(len(self.items)):
                weight_dict[i] = self.weights[i]
            ret = self.items[random_from_weighted_dict(weight_dict)]
        if isinstance(ret,DataClass):
            return ret.v
        return ret
    
    def datatype(self):
        dtype = None
        items = self.items
        for it in items:
            if type(it) in [str,int]:
                t = type(it)
            else:
                t = it.datatype()
            if dtype == None:
                dtype = t
            elif t != dtype:
                raise Exception("Cannot mix dependency datatypes.")
        return dtype
    
    def __repr__(self):
        s = self.__class__.__name__+"({})".format(",".join([str(item) for item in self.items]))
        if self.v == None:
            return s
        return s+" [{}]".format(hex(self.v))

class Const(Value):
    def __init__(self,val,bitnum,**kwargs):
        Value.__init__(self,val,val,bitnum,**kwargs)
    def Policy_v(self,newval):
        if newval != None:
            assert type(newval) == int

class String(Enum):
    def __repr__(self):
        s = self.__class__.__name__
        if hasattr(self,"items"):
            s += "({})".format(",".join(["{}".format(repr(item)) for item in self.items]))
        if self.v == None:
            return s
        return s+" [{}]".format(repr(self.v))

class Bytes(DataClass,Data):
    def __init__(self,obj=None,):
        DataClass.__init__(self)
        Data.__init__(self)
        if obj == None:
            return
        if type(obj) == bytes:
            self.add(obj)
        else:
            raise Exception("Bytes object requires a bytestring (got {})".format(type(obj)))
    
    def value(self):
        return self
    
    def datatype(self):
        return Data

class RandomBytes(Bytes):
    def __init__(self,numbytes,charset=[i for i in range(256)]):
        super().__init__()
        self.charset = charset
        self.set_attribute("numbytes",numbytes)
    
    def value(self):
        numbytes = self.get_attribute("numbytes")
        if isinstance(numbytes,DataClass):
            numbytes = numbytes.v
        if len(self):
            self.reset()
        self.add(bytes([random.choice(self.charset) for i in range(numbytes)]))
        return self

class Apply(DataClass):
    def __init__(self,func,*args,**kwargs):
        DataClass.__init__(self)
        self.func = func
        self.argnum = len(args)
        for i in range(len(args)):
            self.set_attribute("arg{}".format(i),args[i])
    
    def __repr__(self):
        s = self.__class__.__name__+"({})".format(
            ",".join(
                [
                    self.func.__name__,
                    ",".join(
                        [str(self.get_attribute("arg{}".format(i))) for i in range(self.argnum)]
                    )
                ]
            )
        )
        if self.v == None:
            return s
        return s+" [{}]".format(self.v)
    
    def value(self):
        args = []
        for i in range(self.argnum):
            arg = self.get_attribute("arg{}".format(i))
            if isinstance(arg,DataClass):
                args.append(arg.v)
            else:
                args.append(arg)
#         if "len" in repr(self.func):
#             print("running {} with args {}, result is {}".format(self.func,args,self.func(*args)))
        return self.func(*args)
    
    def datatype(self):
        if self.v == None:
            return None
        return type(self.v)

class Empty(DataClass):
    def __repr__(self):
        return "Empty (unspecified value)"
    def value(self):
        raise NotImplementedError("Empty node \"{}\" was never filled with data.".format(self.owner.name()))
    def datatype(self):
        return None

class Xref(DataClass):
    def __new__(cls,region):
        assert isinstance(region,Region)
        if region.xref != None:
            return region.xref
        ret = DataClass.__new__(cls)
        ret.__init__(region)
        return ret
        
    def __init__(self,region):
        if not hasattr(self,"region"):
            DataClass.__init__(self)
            #self.owner = region
            self.region = region
            self.dependencies.add(region)
            if region.solidified:
                self.solidify()
    
    def __len__(self):
        return len(self.region)
    
    def __getitem__(self,*args,**kwargs):
        return self.region.__getitem__(*args,**kwargs)
    
    def __setitem__(self,*args,**kwargs):
        return self.region.__setitem__(*args,**kwargs)
    
    def expire(self):
        self.tree_root = self.region.root()
        self.region = self.region.name()
        self.dependencies = set()
        self.v = None
#         self.dependencies = set()
#         self.attributes = {}
#         self.ops = []
#         self.dtype = None
#         self.v = None
#         self.owner = None
#         self.solidified = False
    
    def datatype(self):
        if type(self.region) == str:
            return None
        if self.region.data == None or isinstance(self.region.data,Data):
            return Data
        return self.region.data.datatype()
    
    def value(self):
        if isinstance(self.region.data,Data):
            return self.region.data
        try:
            self.bitnum = self.region.data.bitnum
        except:
            pass
        return self.region.data.v
    
    def __repr__(self):
        s = "Xref(\"{}\")".format(self.region.name())
        if self.v == None:
            return s
        return s+" [{}]".format(repr(self.v))

class RegionMeta(type(PolicyTracer)):
    bound_args = []
    bound_kwargs = {}
    def __new__(mcs,name,bases,attrs):
        ret = super().__new__(mcs,name,bases,attrs)
        ret.bound_args = mcs.bound_args
        ret.bound_kwargs = mcs.bound_kwargs
        return ret
    
    def __init__(mcs,name,bases,namespace):
        type.__init__(mcs,name,bases,namespace)
        super().__init__(name,bases,namespace)

def Subclass(cls,*args,**kwargs):
    RegionMeta.bound_args = cls.bound_args+list(args)
    RegionMeta.bound_kwargs = cls.bound_kwargs
    for k,v in kwargs:
        RegionMeta.bound_kwargs[k] = v
    class RegionWithBoundFlipArgs(cls):
        pass
    RegionMeta.bound_args = []
    RegionMeta.bound_kwargs = {}
    return RegionWithBoundFlipArgs

class Region(PolicyTracer,metaclass=RegionMeta):
    #tracer_ignore = ["flip"]
    
    def __init__(self,*args,**kwargs):
        # args and kwargs shall be ignored.
        self.children = {}
        self.data = None
        self.tag = None
        self.parent = None
        self.parent_index = None
        self.phantom_mode = True
        self.solidified = False
        self.constructed = False
        self.flipfunc_source = None
        self.xref = None
        self.order = []
    def Policy_xref(self,newval):
        assert (self.xref == None) or (newval == None)
    def Policy_data(self,newval):
        if not isinstance(newval,DataClass) and newval != None:
            assert isinstance(newval,Data)
            assert self.solidified
    
    def enable_phantom_mode(self):
        if not self.phantom_mode:
            self.phantom_mode = True
            for child in self:
                child.enable_phantom_mode()
    
    def disable_phantom_mode(self):
        if self.phantom_mode:
            self.phantom_mode = False
            for child in self:
                child.disable_phantom_mode()
    
    def heritage(self):
        ret = []
        node = self
        while node.parent:
            ret.append((node.tag,node.parent_index))
            node = node.parent
        return list(reversed(ret))
    
    def pretty_name(self):
        ret = self.token_to_string((self.tag,self.parent_index))
        if isinstance(self.data,DataClass):
            ret += " ["+str(self.data)+"]"
        return ret
    
    def _display_helper(self,prefix=""):
        out = []
        if self.parent == None:
            out.append("root")
        else:
            out.append(prefix+self.pretty_name())
        for tag,index in self.order:
            out.extend(self.children[tag][index]._display_helper(prefix+"| "))
        return out
    
    def __repr__(self):
        return "Region({})".format(self.name())
    
    def display(self):
        return "\n".join(self._display_helper())
    
    def __iter__(self):
        for tag in self.children.keys():
            for index,child in self.children[tag].items():
                yield child
    
    def root(self):
        r = self
        while r.parent != None:
            r = r.parent
        return r
    
    def string_to_token(self,tag):
        if ":" in tag:
            spl = tag.split(":")
            if len(spl) > 2:
                raise Exception("Failed to parse token {}".format(tag))
            tag = spl[0]
            index = None if not spl[1] else int(spl[1])
        else:
            tag = tag
            index = 0
        return (tag,index)
    
    def token_to_string(self,token):
        if token[1]:
            return "{}:{}".format(*token)
        return token[0]
    
    def identifier_to_tokenlist(self,identifier):
        if identifier[0] == "/":
            ret = []
        else:
            ret = self.heritage()
        for token in identifier.split("/"):
            if not token or token == ".":
                continue
            if token == "..":
                if not len(ret):
                    raise Exception("Failed to traverse up - hit root node.")
                del ret[-1]
                continue
            ret.append(self.string_to_token(token))
        return ret
    
    def tokenlist_to_identifier(self,tokenlist):
        return "/"+"/".join([self.token_to_string(token) for token in tokenlist])
    
    def name(self):
        try:
            return self.tokenlist_to_identifier(self.heritage())
        except AttributeError:
            return "Uninitialized"
    
    def get_child_by_token(self,token):
        tag,index = token
        try:
            if index == None:
                return None
            return self.children[tag][index]
        except KeyError:
            return None
    
    def expire(self):
        for child in self:
            child.expire()
        if self.xref:
            self.xref.expire()
        del self
    
    def set_child_by_token(self,token,value=None):
        if self.solidified:
            raise Exception("Cannot modify Region object {} - it has already been solidified.".format(self.name()))
        flipfunc = None
        tag,index = token
        if value == None:
            node = Region()
        else:
            node = self.get_child_by_token(token)
            if isinstance(value,DataClass):
                if node == None:
                    node = Region()
                    node.data = value
                    value.owner = node
                    node.solidified = value.solidified
                else:
                    node.data = value
                    value.owner = node
                    for child in node:
                        del child #child.expire()
                    node.children = {}
                    node.order = []
                    node.solidified = node.solidified and value.solidified
                    #return node
            elif issubclass(value,Region):
                if node == None:
                    node = value()
                flipfunc = value.flip
            else:
                raise Exception("this shouldn't happen")
        node.parent = self
        node.tag = tag
        if tag not in self.children.keys():
            self.children[tag] = {}
        index = len(self.children[tag]) if index == None else index
        node.parent_index = index
        self.children[tag][index] = node
        if not self.phantom_mode:
            node.disable_phantom_mode()
        node.construct(flipfunc)
        return node
    
    def __setitem__(self,identifier,value):
        if not isinstance(value,DataClass):
            if not issubclass(type(value),type):
                raise Exception("Right hand side of assignment expression must be either a DataClass instance, or a Region class object (got instance of type {})".format(value.__class__.__name__))
            if not issubclass(value,Region):
                raise Exception("Right hand side of assignment expression must be either a DataClass instance, or a Region class object (got class {})".format(value.__name__))
        tokenlist = self.identifier_to_tokenlist(identifier)
        node = self.root()
#         if tokenlist[-1] not in self.order:
#             self.order.append(tokenlist[-1])
        for token in tokenlist[:-1]:
            newnode = node.get_child_by_token(token)
            if newnode == None:
                if self.phantom_mode:
                    node = node.set_child_by_token(token)
                else:
                    raise Exception("Couldn't find node for token {} in identifier {}".format(token,identifier))
            else:
                node = newnode
        child = node.set_child_by_token(tokenlist[-1],value)
        order_next = (child.tag,child.parent_index)
        if order_next not in node.order:
            node.order.append(order_next)
    
    def __getitem__(self,identifier):
        node = self.root()
        for token in self.identifier_to_tokenlist(identifier):
            key,index = token
            if index == None:
                if key not in self.children:
                    self.children[key] = {}
                return Group(self.children[key].values())
                #raise Exception("Failed to parse token \"{}:\" : omission of index number only valid syntax on LHS of assignment expression.".format(token[0]))
            newnode = node.get_child_by_token(token)
            if newnode == None:
                if self.phantom_mode:
                    node = node.set_child_by_token(token)
                else:
                    raise Exception("Couldn't find node for token {} in identifier {}".format(token,identifier))
            else:
                node = newnode
        if node.xref == None:
            node.xref = Xref(node)
        return node.xref
    
    def __del__(self):
        for child in self:
            del child
        del self
    
    def _solidify(self):
        if self.solidified:
            return True
        
        self.solidified = True
        
        if self.data != None:
            self.data.solidify()
            return True
        
        for child in self:
            try:
                child._solidify()
            except DependencyError:
                self.solidified = False
        if not self.solidified:
            raise DependencyError
        
        self.data = Data()
        for tag,index in self.order:
            child = self.children[tag][index]
            if hasattr(child.data,"endian"):
                endian = child.data.endian
            else:
                endian = "big"
            self.data.add(self.children[tag][index].data,endian=endian)
        return True
    
    def assert_solidifiable(self,stack=[]):
        self.name()
        if isinstance(self.data,Data):
            return
        ct = 0
        for child in self:
            child.assert_solidifiable(stack)
            ct += 1
        if ct == 0:
            if self.data == None:
                raise Exception("Unable to solidify leaf node {} - it was never assigned a value.".format(self.name()))
            self.data.assert_solidifiable(stack)
    
    def solidify(self):
        if self.solidified:
            return
        self.assert_solidifiable()
        while True:
            try:
#                 if self.flipfunc_source != None:
#                     self.run_flipfunc()
                self._solidify()
                break
            except DependencyError:
                pass
    
    # There are implementation problems with re-generating values on the fly, without rebuilding
    # the syntax tree. If we simply regenerate the data structures without re-running the code
    # that generated them in the first place, then the logic between the lines of code is lost,
    # breaking the core assertion that you can build the file procedurally using regular python,
    # ignoring the lazy evaluation capabilities of the grammar. If we re-run the flip() functions
    # at each re-generation, then we run into problems properly correctly counting references to
    # labels with auto-incrementing indices, i.e. self["tag:"] = blah . As a result, re-running
    # the flip() functions requires either complicated marking of regions with auto-incrementing
    # indices, or just deleting the whole tree and building it from scratch, defeating the purpose
    # of the liquefy() functionality to begin with.
    def liquefy(self):
        raise NotImplementedError("This feature was removed from Flipside, see above for details on why.")
        if self.solidified == False:
            return
        self.solidified = False
        if isinstance(self.data,Data):
            del self.data
            self.data = None
        elif isinstance(self.data,DataClass):
            self.data.liquefy()
        for child in self:
            child.liquefy()
    
    def pretty_name(self):
        ret = self.token_to_string((self.tag,self.parent_index))
        if isinstance(self.data,DataClass):
            ret += " ["+str(self.data)+"]"
        return ret
    
    def run_flipfunc(self,flipfunc=None):
        if self.solidified:
            return
        if "__func__" in dir(flipfunc):
            flipfunc = flipfunc.__func__
        if self.bound_args and self.bound_kwargs:
            return flipfunc(self,*self.bound_args,**self.bound_kwargs)
        if self.bound_args:
            return flipfunc(self,*self.bound_args)
        if self.bound_kwargs:
            return flipfunc(self,**self.bound_kwargs)
        return flipfunc(self)
#         if self.flipfunc_source == None:
#             source = list(filter(None,[line.rstrip() for line in getsource(flipfunc).split("\n")]))
#             while True:
#                 breakflag = False
#                 for i in range(len(source)):
#                     if source[i][0] not in [" ","\t"] and source[i][0] != "#":
#                         breakflag = True
#                         break
#                 if breakflag:
#                     break
#                 for i in range(len(source)):
#                     if source[i][0] == "#":
#                         continue
#                     if source[i][0] == " ":
#                         source[i] = source[i][4:]
#                     elif source[i][0] == "\t":
#                         source[i] = source[i][1:]
#             self.flipfunc_source = "\n".join(source)
#         print(self.flipfunc_source)
#         exec(self.flipfunc_source,__main__.__dict__)
#         __main__.__dict__["flip"](self)
    
#     def run_flipfunc(self,flipfunc,*args,**kwargs):
#         for arg in args:
#             assert type(arg) == str
#         flip = getsource(flipfunc).split("\n")
#         for l in flip:
#             if re.match(r'^\s*def\s+[a-zA-Z_][a-zA-Z_0-9]*\s*\((.*)\)\s*:\s*$',l):
#                 re.sub(r'\([^\)]*\)',"(self,{})".format(",".join(args,["{}={}".format(k,v) for k,v in kwargs.items()])))
    
    def construct(self,flipfunc=None):
        if self.constructed:
            return
        if flipfunc == None:
            if hasattr(self,"flip"):
                self.run_flipfunc(self.flip)
        else:
            self.run_flipfunc(flipfunc)
        for child in self:
            if hasattr(child,"flip"):
                child.construct(child.flip)
        self.constructed = True

class Xref(DataClass):
    def __new__(cls,region):
        assert isinstance(region,Region)
        if region.xref != None:
            return region.xref
        ret = DataClass.__new__(cls)
        return ret
        
    def __init__(self,region):
        if not hasattr(self,"region"):
            DataClass.__init__(self)
            #self.owner = region
            self.region = region
            self.dependencies.add(region)
            if region.solidified:
                self.solidify()
    
    def __getattr__(self,name):
        try:
            return object.__getattribute__(self,name)
        except AttributeError:
            try:
                return getattr(object.__getattribute__(self,"region"),name)
            except AttributeError:
                raise
    
    def __getitem__(self,name):
        return self.region.__getitem__(name)
    
    def __setitem__(self,name,value):
        return self.region.__setitem__(name,value)
    
    def expire(self):
        self.tree_root = self.region.root()
        self.region = self.region.name()
        self.dependencies = set()
        self.v = None
#         self.dependencies = set()
#         self.attributes = {}
#         self.ops = []
#         self.dtype = None
#         self.v = None
#         self.owner = None
#         self.solidified = False
    
    def datatype(self):
        if type(self.region) == str:
            return None
        if self.region.data == None or isinstance(self.region.data,Data):
            return Data
        return self.region.data.datatype()
    
    def value(self):
        if isinstance(self.region.data,Data):
            return self.region.data
        try:
            self.bitnum = self.region.data.bitnum
        except:
            pass
        return self.region.data.v
    
    def __repr__(self):
        s = "Xref(\"{}\")".format(self.region.name())
        if self.v == None:
            return s
        return s+" [{}]".format(repr(self.v))

class Group(PolicyTracer):
    def __init__(self,regions):
        self.regions = regions
    def solidify(self):
        for region in self.regions:
            region.solidify()
    def __iter__(self):
#         if False in [region.solidified for region in self.regions]:
#             raise Exception("This region group must be solidified before accessing its elements.")
        for region in self.regions:
            yield Xref(region)
    def __len__(self):
        return len(self.regions)
    

class Flipside(PolicyTracer):
    def __init__(self,template):
        self.template = template()
        self.template.construct()
        self.template.disable_phantom_mode()
        
        self.template.solidify()
    
    def display_tree(self):
        return self.template.display()
    
    def display_data(self):
        return self.template.data.display()

    def __bytes__(self):
        return bytes(self.template.data)
        
    def __repr__(self):
        return self.display_tree()
    
    def __getitem__(self,*args,**kwargs):
        return self.template.__getitem__(*args,**kwargs)
    
    def __len__(self):
        if self.template.data == None:
            return None
        return len(self.template.data)
    
    
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        