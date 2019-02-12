import traceback
import re
import sys
from collections import deque

class ClassAttrs(type):
    pass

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
            if callable(value) or isinstance(value, staticmethod) or isinstance(value, classmethod):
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
        mcs.last_depth = depth
        if mcs.history == None:
            if mcs.searchstr != None:
                if mcs.search_found_depth == None:
                    if re.search(mcs.searchstr,s):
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
                    mcs.last_success_depth = mcs.depth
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
            if get_ignore_flag():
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
                mcs.depth += 1
                try:
                    mcs.log("| "*mcs.depth + "RETURN: {}".format(to_str(result)))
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
                        raise e.with_traceback(tb_orig)
                    else:
                        raise
            return result
        ret = tracer_wrapper
        ret.__tracer_func__ = f
        return ret

def tracer_ignore(func,*args,**kwargs):
    func.__tracer_ignore__ = True
    return func

def configure_tracer(enable=True,history_length=100,quiet=True,searchstr=None,suppress_tracer_errors=True):
    global Tracer
    
    ClassAttrs.history = None
    ClassAttrs.searchstr = None
    ClassAttrs.search_found_depth = None
    ClassAttrs.suppress_tracer_errors = None
    ClassAttrs.depth = 0
    ClassAttrs.last_success_depth = 0
    ClassAttrs.last_depth = -1
    
    if history_length != None:
        TracerMeta.history = deque(maxlen=history_length)
    else:
        TracerMeta.history = None
    TracerMeta.suppress_tracer_errors = suppress_tracer_errors
    TracerMeta.searchstr = searchstr
    if enable:
        class Tracer(metaclass=TracerMeta):
            pass
    else:
        class Tracer(object):
            pass

configure_tracer()










