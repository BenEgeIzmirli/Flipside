from Flipside.Region import Region
from Flipside.DataClasses import *

class URLScheme(Region):
    # protocol should be a string.
    def flip(self,protocol=None):
        self["protocol"] = RandomUrlChars(UInt(3,1,MAXVAL)) if protocol is None else String(protocol)
        self["delimiter"] = String("://")

class URLHost_Subdomain(Region):
    # subdomain_name should be a string.
    def flip(self,subdomain_name=None,first=False):
        if not first:
            self["dot"] = String(".")
        self["subdomain"] = RandomUrlChars(UInt(3,1,MAXVAL)) if subdomain_name is None else String(subdomain_name)

class URLHost_Port(Region):
    # known_port should be a numeric string.
    def flip(self,known_port=None):
        self["colon"] = String(":")
        self["port"] = String(str(UInt(32,0,65535).value)) if known_port is None else String(known_port)

class URLHost(Region):
    # known_components should be a list of strings. ex: ["microsoft","com"]
    def flip(self,known_components=[],known_port=None):
        first = True
        while RepeatAboutNTimes(1):
            self["subdomain:"] = URLHost_Subdomain(first=first)
            first = False
        for component in known_components:
            self["subdomain:"] = URLHost_Subdomain(subdomain_name=component,first=first)
            first = False
        if Maybe(3):
            self["port"] = URLHost_Port()

class URLPath_Segment(Region):
    # pathname should be a string.
    def flip(self,pathname=None):
        self["delimiter"] = String("/")
        self["path"] = RandomUrlChars(UInt(5,1,MAXVAL,lean=-1)) if pathname is None else String(pathname)

class URLPath(Region):
    # known_paths should be a list of strings.
    def flip(self,known_paths=[]):
        for path in known_paths:
            self["segment:"] = URLPath_Segment(path)
        while RepeatAboutNTimes(1):
            self["segment:"] = URLPath_Segment()

class URLQuery_Parameters(Region):
    # name and value should be strings.
    def flip(self,name=None,value=None,first=False):
        self["delimiter"] = String("?") if first else String("&")
        self["name:"] = String(name) if name is not None else RandomUrlChars(UInt(3,1,MAXVAL,lean=-1))
        self["equals:"] = String("=")
        self["value"] = String(value) if value is not None else RandomUrlChars(UInt(3,1,MAXVAL,lean=-1))

class URLQuery(Region):
    # known_parameters should be a dictionary with type(key)==str and type(value)==str.
    # ex: {"idToken":"eyJ....."}
    def flip(self,known_parameters={}):
        first = True
        for name,value in known_parameters.items():
            self["parameter:"] = URLQuery_Parameters(name,value,first=first)
            first = False
        while RepeatAboutNTimes(1):
            self["parameter:"] = URLQuery_Parameters(first=first)
            first = False

class URL(Region):
    STRING_STRICTNESS = 0.95
    def flip(self):
        self["scheme:"] = URLScheme(Choose(["http","https"]))
        self["host:"] = URLHost(["microsoft","com"])
        self["path:"] = URLPath()
        self["query:"] = URLQuery()
