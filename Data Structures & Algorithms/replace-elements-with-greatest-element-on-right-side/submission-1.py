class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max_right = -1

        for i in range(len(arr)-1,-1,-1):
            current = arr[i] # 记录当前值
            arr[i] = max_right # replace
            max_right = max(current,max_right) #update max_right
        return arr

        