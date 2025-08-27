'''Parse NCBI RefSeq/GenBank summary files'''


# pylint: disable=too-few-public-methods
class SummaryReader(object):
    '''An Iterator-like class for assembly summary files'''
    def __init__(self, infile):
        """TODO: Implement this function"""
        self._file = infile
        header = self._file.readline().rstrip('\n')
        self._fields = header.split('\t')

    def __iter__(self):
        return self

    def __next__(self):
        entry = {}
        line = self._file.readline().rstrip('\n')
        if line == '':
            raise StopIteration
        parts = line.split('\t')
        for i, val in enumerate(parts):
            entry[self._fields[i]] = val
        return entry

    next = __next__
# pylint: enable=too-few-public-methods
