class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for st in strs:
            encoded += f'{len(st)}#{st}'
        return encoded

    def decode(self, s: str) -> List[str]:
        offset= 0
        strs = []
        while offset < len(s):
            delimiter = s.find('#', offset)
            length = int(s[offset:delimiter])
            offset = delimiter + 1
            strs.append(s[offset:offset+length])
            offset += length
        return strs