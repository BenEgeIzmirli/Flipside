import Flipside.ConfigDefault
import builtins

def _give_getter(name):
    _name = "_{}".format(name)
    def _getconfig(self):
        if not hasattr(self,_name):
            return getattr(Flipside.ConfigDefault, name)
        return getattr(self,_name)
    return _getconfig

def _give_setter(name):
    _name = "_{}".format(name)
    def _setconfig(self,value):
        if getattr(self,name) != value:
            setattr(self,_name,value)
            self.frozen_config = None
    return _setconfig

def _give_deleter(name):
    _name = "_{}".format(name)
    def _delconfig(self,value):
        delattr(self,_name)
    return _delconfig

properties = {"__all__":[]}
for name in dir(Flipside.ConfigDefault):
    if name.startswith("_"):
        continue
    properties[name] = property(_give_getter(name),_give_setter(name),_give_deleter(name))
    properties["__all__"].append(name)

class _Config(type("_ConfigSuper",(object,),properties)):
    frozen_config = None
    def __repr__(self):
        s = ""
        for name in self.__all__:
            s += "{} = {}\n".format(name,getattr(self,name))
        return s
    def sync(self,configdict):
        for name,value in configdict.items():
            setattr(self,name,value)
    def freeze(self):
        if self.frozen_config is not None:
            return self.frozen_config
        ret = self.__class__()
        for name in self.__all__:
            setattr(ret,name,getattr(self,name))
        return ret


if "FlipsideConfigModule" not in dir(builtins):
    builtins.FlipsideConfigModule = _Config()
Config = builtins.FlipsideConfigModule


