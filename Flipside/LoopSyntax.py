import numpy
from Flipside.trash.DataClass import *
from Flipside.util.BasicSyntax import *

# _REPEAT(8) -> repeat anywhere from 0 to infinity times, avg 8
# _REPEAT(8,1) -> repeat anywhere from 1 to infinity times, avg 8
# _REPEAT(8,1,32) -> repeat anywhere from 1 to 32 times, avg 8
# _REPEAT(None,None,32) -> repeat anywhere from 0 to 32 times, avg 16
class _REPEAT(DataClass, globaltype=True):

    parent_region = Parameter(typing=[Types.get_global_type("Region")])

    break_iteration = InstanceVariable(
        default=False,
        typing=[bool]
    )

    avgval = NotImplemented
    lower = NotImplemented
    upper = NotImplemented

    def __iter__(self):
        if self.parent_region.staging_mode:
            self.parent_region.parsingeventloop.register_loop_start(self)
            yield -1
            self.parent_region.parsingeventloop.register_loop_end()
            return

        parse_mode = self.parent_region.parse_mode
        parsingeventloop = self.parent_region.parsingeventloop

        lower = self.lower
        if lower in (MINVAL,None):
            lower = 0

        upper = self.upper
        if upper in (MAXVAL,None):
            upper = 9999999

        avgval = self.avgval
        if avgval is None:
            avgval = (upper - lower)/2 + lower

        if not parse_mode:
            # With this technique, the mean upper bound of the loop will always be avgval.
            # The shape and scale parameters were chosen arbitrarily because they yield a pretty nice distribution
            # for this use case.
            shape,scale = numpy.sqrt(avgval*10),numpy.sqrt(avgval/10)
            upper = int(numpy.random.gamma(shape,scale))

        ct = 0
        while ct < upper:
            yield ct
            ct += 1
            if self.break_iteration:
                break



# repeat exactly N times
class REPEAT_EXACTLY(_REPEAT):
    avgval = None
    lower = Parameter(
        typing=[int]
    )
    upper = property(lambda self: self.lower)

# repeat between lower and upper times, with an average of avgval (halfway between lower and upper if unspecified)
class REPEAT(_REPEAT):
    lower = Parameter(
        typing=[int]
    )
    upper = Parameter(
        typing=[int,MAXVALtype]
    )
    avgval = Parameter(
        default=None,
        typing=[int,type(None)]
    )

# repeat any number of times, with an average of avgval (default 5)
class STAR(_REPEAT):
    lower = None
    upper = None
    avgval = Parameter(
        default=5,
        typing=[int]
    )

# repeat one to infinity times, with an average of avgval (default 5)
class PLUS(STAR):
    lower = 1

# repeat either 0 or 1 times.
class QMARK(_REPEAT):
    avgval = None
    lower = 0
    upper = 1

