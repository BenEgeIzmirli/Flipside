from Flipside.util.Traversable import Traversable
import Flipside.util.Types as Types
from Flipside.Interfaces.metainterfaces.ManagedParameterClass import *


class SymbolicOperation(ManagedParameterClass, globaltype=True):
    target = Parameter(typing=[Types.get_global_type("Region"), Types.get_global_type("StateVariableDict")])

    key = Parameter(typing=str)

    value = Parameter()


class SymbolicOperationTree(ManagedParameterClass, globaltype=True):
    pass