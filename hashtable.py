# hashtable.py

BLANK = object()

class HashTable:
    def __init__(self, size):
        self._pairs = capacity * [None]

    def __len__(self):
        return len(self._pairs)

    def __setitem__(self, key, value):
        self._pairs[self._index(key)] = Pair(key, value)

    def __getitem__(self, key):
        pair = self._pairs[self._index(key)]
        if pair is None:
            raise KeyError(key)
        return pair.value
    
    def __contains__(self, key):
        try:
            self[key]
        except KeyError:
            return False
        else:
            return True

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default # if no value given the key is returned, KeyError is raised returning default value - if no default value is set, it returns None

    @property
    def pairs(self):
        return [pair for pair in self._pairs if pair]

    @property
    def values(self):
        return [pair.value for pair in self.pairs]

    def __delitem__(self, key):
        if key in self:
            self._pairs[self._index(key)] = None
        else:
            raise KeyError(key)
    
    def _index(self, key):
        return hash(key) % len(self)

    

# THIS IS HOW YOU WRITE A PLACEHOLDER TEST AND TELL PYTEST TO SKIP IT UNCONDITIONALLY UNTIL LATER

# import pytest
# @pytest.mark.skip
# def test_should_not_shrink_when_removing_elements():
    # pass

