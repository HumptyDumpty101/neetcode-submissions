class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}
        for num in nums:
            freqMap[num] = freqMap.get(num, 0) + 1
        
        maxFreq = 0
        for key,value in freqMap.items():
            if value>maxFreq:
                maxFreq = value
        
        answerList = [[] for _ in range(maxFreq + 1)]
        for key,value in freqMap.items():
            answerList[value].append(key)
        
        answer = []
        
        i = maxFreq
        while i>0 and len(answer) < k:
            for j in answerList[i]:
                answer.append(j)

                if len(answer) == k:
                    break
            i-=1
        
        return answer