'''Parse NCBI RefSeq/GenBank summary files'''


# pylint: disable=too-few-public-methods
class SummaryReader(object):
    """An Iterator-like class for assembly summary files"""

    def __init__(self, infile):
        """Initialize the reader with a file handle and read the header line"""
        self._infile = infile
        # Read the first line to get field names
        header_line = self._infile.readline().strip()
        if header_line.startswith('#'):
            # Remove the leading '#' if present
            header_line = header_line[1:].strip()
        self._fields = header_line.split('\t')

    def __iter__(self):
        """Return self to make this class iterable"""
        return self

    def __next__(self):
        """Read the next line and return a dictionary of field->value mappings"""
        line = self._infile.readline()
        if not line:
            raise StopIteration
        
        line = line.strip()
        if not line:
            # Skip empty lines
            return self.__next__()
        
        parts = line.split('\t')
        entry = {}
        for i, val in enumerate(parts):
            if i < len(self._fields):
                entry[self._fields[i]] = val
        return entry

    next = __next__
# pylint: enable=too-few-public-methods
