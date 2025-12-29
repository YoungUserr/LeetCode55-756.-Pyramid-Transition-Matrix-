class Solution:
    def pyramidTransition(self, bottom, allowed):
        from collections import defaultdict
        patterns = defaultdict(list)
        
        for pattern in allowed:
            key = pattern[:2]  
            value = pattern[2]  
            patterns[key].append(value)
        
        def canBuild(current_level, next_level_index=0, next_level=""):
            if len(current_level) == 1:
                return True
            
            if next_level_index == len(current_level) - 1:
                return canBuild(next_level, 0, "")
            
            pair = current_level[next_level_index:next_level_index + 2]
            
            if pair not in patterns:
                return False
            
            for top_char in patterns[pair]:
                if canBuild(current_level, next_level_index + 1, next_level + top_char):
                    return True
            
            return False
        
        return canBuild(bottom)