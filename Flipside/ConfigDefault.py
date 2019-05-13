
# If this is 1, anything in a Maybe() block or a RepeatAboutNTimes()
# block will not be executed. If it is 0, Maybe(3) corresponds to
# a one-in-three chance of that block getting executed, and
# RepeatAboutNTimes(3) will execute the block about three times, etc.
# At -1, Maybe(3) will have a one-in-1.5 chance of executing, and
# RepeatAboutNTimes(3) will execute about 6 times, etc.
INNOVATION_STRICTNESS = 0.0

INTEGER_STRICTNESS = 1.0

BYTES_STRICTNESS = 1.0
UNICODE_ENCODING_STRICTNESS = 1.0
UNICODE_ENCODING = None
RANDOMSTRING_LENGTH_STRICTNESS = 1.0

TREE_MANGLE_STRICTNESS = 1.0
TREE_MANGLE_OPERATIONS = {
    "move_swap" : 1.0,
    "move_randomly" : 1.0,

    "duplicate_consecutive" : 1.0,
    "duplicate_randomly" : 1.0,

    "remove_randomly" : 1.0
}