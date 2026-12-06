class Solution:
    def encode(self, strs: list[str]) -> str:
        parts = []
        for s in strs:
            parts.append(f"{len(s)}#{s}")   
        return "".join(parts)

    def decode(self, s: str) -> list[str]:
        res = []
        i = 0
        while i < len(s):
  
            j = s.find("#", i)
            length = int(s[i:j])
            i = j + 1
        
            res.append(s[i : i + length])
    
            i += length
        return res
