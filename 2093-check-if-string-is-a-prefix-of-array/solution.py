class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx=0
        n=len(s)
        for w in words:
            end=idx+len(w)
            if end>n or s[idx:end]!=w:
                return False
            idx=end
            if idx==n:
                return True
        return False

