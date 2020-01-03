from Flipside.Region import Region
from Flipside.DataClasses import *
from urllib.parse import urlparse,quote,unquote

# todo: incorporate // as a relative modifier or path fuckery fuzz case

class URLScheme(Region):
    # protocol should be a string.
    def flip(self,protocol=""):
        if not protocol:
            return
        self["protocol"] = RandomUrlChars(UInt(3,1,MAXVAL)) if not protocol else String(protocol)
        self["delimiter"] = String("://")

class URLLogin(Region):
    def flip(self,login=[]):
        if Maybe(3):
            self["user"] = String(login[0]) if login else RandomUrlChars(UInt(3))
            self["delimiter"] = String(":")
            self["pass"] = String(login[1]) if login else RandomUrlChars(UInt(3))
            self["at"] = String("@")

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
    RANDOMSTRING_LENGTH_STRICTNESS = 0.
    # pathname should be a string.
    def flip(self,pathname=None):
        self["delimiter"] = String("/")
        self["path"] = RandomUrlChars(10) if pathname is None else String(pathname)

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
        try_parse_urls(self,value)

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

class URLFragment_Parameters(Region):
    # name and value should be strings.
    def flip(self,name=None,value=None,first=False):
        self["delimiter"] = String("#") if first else String("&")
        self["name:"] = String(name) if name is not None else RandomUrlChars(UInt(3,1,MAXVAL,lean=-1))
        self["equals:"] = String("=")
        try_parse_urls(self,value)

class URLFragment(Region):
    # known_parameters should be a dictionary with type(key)==str and type(value)==str.
    # ex: {"idToken":"eyJ....."}
    def flip(self,known_parameters={}):
        first = True
        for name,value in known_parameters.items():
            self["parameter:"] = URLFragment_Parameters(name,value,first=first)
            first = False
        while RepeatAboutNTimes(1):
            self["parameter:"] = URLFragment_Parameters(first=first)
            first = False

class BaseURLClass(Region):
    def flip(self, scheme="", login=[], host=[], path=[], query={}, fragment={},pr=None):
        global urlclass
        if type(self) != BaseURLClass:
            urlclass = type(self)
        if pr is not None:
            if scheme is not None:
                scheme = pr.scheme or None
            if host is not None:
                host = pr.netloc or None
                if host is not None:
                    host = list(filter(None,host.split(".")))
            if path is not None:
                path = pr.path or None
                if path is not None:
                    path = list(filter(None,path.split("/")))
            if query is not None:
                query = pr.query or None
                if query is not None:
                    query = query.split("&")
                    query = {q.split("=")[0]:q.split("=")[1] for q in query}
            if fragment is not None:
                fragment = pr.fragment or None
                if fragment is not None:
                    fragment = fragment.split("&")
                    fragment = {f.split("=")[0]:f.split("=")[1] for f in fragment}
        if scheme is not None:
            self["scheme:"] = URLScheme(scheme)
        if login is not None:
            self["login:"] = URLLogin(login)
        if host is not None:
            self["host:"] = URLHost(host)
        if path is not None:
            self["path:"] = URLPath(path)
        if query is not None:
            self["query:"] = URLQuery(query)
        if fragment is not None:
            self["fragment:"] = URLFragment(fragment)

class _URL(BaseURLClass):
    pass

urlclass = _URL

def try_parse_urls(self,value):
    global urlclass
    if value is not None:
        url = urlparse(unquote(value))
    else:
        url = None
    if url is not None and url.netloc:
        self["value"] = UrlEncodedString(_URL(pr=url))
    else:
        self["value"] = String(value) if value is not None else RandomUrlChars(UInt(3,1,MAXVAL,lean=-1))
