class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in  wordList:
         return 0
        l=collections.defaultdict(list)
        for word in wordList:
            for j in range(len(word)):
                p=word[:j]+"*"+word[j+1:]
                l[p].append(word)
        visit=set([beginWord])
        q=deque([beginWord])
        res=1
        while q:
            for i in range(len(q)):
                w=q.popleft()
                if w==endWord:
                    return res
                for j in range(len(w)):
                    p=w[:j]+"*"+w[j+1:]
                    for neww in l[p]:
                        if neww not in visit:
                            visit.add(neww)
                            q.append(neww)
            res+=1
        return 0