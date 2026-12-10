class Solution:
    def arrayChange(self, nums: list[int], o: list[list[int]]) -> list[int]:
        n={}
        for i in range(len(nums)):
            if nums[i] in n:
                n[nums[i]].append(i)
            else:
                n[nums[i]]=[i]
        for i in o:
            n[i[1]]=[n[i[0]].pop()]
            if n[i[0]] ==[]:
                n.pop(i[0])
        for i in n:
            for j in n[i]:
                nums[j]=i
        print(nums)
        return nums

        