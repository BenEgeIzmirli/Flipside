

# The match() function should always return an instance of this object.
class Match:
    def __init__(self, dataobj=None, length=None):
        # Should hold the initial Data object that was matched against.
        self.dataobj = dataobj

        # Should hold the number of bits that were matched from the initial Data object.
        # A value of None indicates a negative match, and a value of 0 indicates a successful
        # match with 0 length.
        self.length = length

    def successful(self):
        return self.length is not None

    _matched_dataobj = None
    @property
    def matched_dataobj(self):
        if self._matched_dataobj is None and self.successful() and self.dataobj is not None:
            self._matched_dataobj = self.dataobj[:self.length]
        return self._matched_dataobj

    def __repr__(self):
        return "Match[length={}, dataobj={}]".format(self.length,self.dataobj)