
# If this is 1, anything in a Maybe() block or a RepeatAboutNTimes()
# block will not be executed. If it is 0, Maybe(3) corresponds to
# a one-in-three chance of that block getting executed, and
# RepeatAboutNTimes(3) will execute the block about three times, etc.
# At -1, Maybe(3) will have a one-in-1.5 chance of executing, and
# RepeatAboutNTimes(3) will execute about 6 times, etc.
INNOVATION_STRICTNESS = 0.0

INTEGER_STRICTNESS = 1.0

BYTES_STRICTNESS = 1.0

# If this is None, then Unicode characters will be encoded using the
# encoding specified in the "output_encoding" parameter of the String
# class. If it is non-None, then Unicode characters will be placed into
# the output using the code point of the character. For instance, the
# "㋡" character is code point 32E1, and its UTF-8 encoded form is
# b'\xe3\x8b\xa1'. If UNICODE_ENCODING_STYLE = None, then b'\xe3\x8b\xa1'
# will be placed into the final bytestring.
#
# Non-None values for this variable will be used as a format string into
# which the code point will be inserted. The first byte of the code point
# will be passed as the first format string argument, and the second byte
# second. A few common variants:
UNICODE_ENCODING_STYLE = {
    None : 1.0,       # Encode code point into output encoding
    "U+{}{}" : 1.0,   # JavaScript
    "\\u{}{}" : 1.0,  # Python
    "%u{}%u{}" : 1.0, # URL (deprecated)
    "%u{}{}" : 1.0    # IIS
}
STRING_OUTPUT_ENCODING = {
    "utf-8" : 1.0
}
STRING_STRICTNESS = 1.0
STRING_JSON_ESCAPE_CHARS = [
    "\\b", "\\f", "\\n", "\\r", "\\t", "\\\"", "\\\\"
]
STRING_OPERATIONS = {
    "swap_unicode_confusables" : 1.0,
    "insert_zerowidth_unicode" : 1.0,
    "insert_json_escape_chars" : 1.0,
    "remove_randomly" : 1.0,
    "urlencode_randomly" : 1.0
    # "insert_invalid_unicode" : 1.0 # todo
}

ESCAPEDSTRING_STRICTNESS = 1.0

RANDOMSTRING_LENGTH_STRICTNESS = 1.0
RANDOMSTRING_MAXLENGTH_MULTIPLIER = 2
RANDOMSTRING_CHARSET_STRICTNESS = 1.0


############# Global settings #############
# Only modify these using Config.{configname} = newval,
# never by specifying them in the body of a Region object.
# If they are specified in the body of a Region object, they
# will be ignored.

TREE_MANGLE_STRICTNESS = 1.0
TREE_MANGLE_OPERATIONS = {
    "move_swap" : 1.0,
    "move_randomly" : 1.0,

    "duplicate_consecutive" : 1.0,
    "duplicate_randomly" : 1.0,

    "remove_randomly" : 1.0
}

