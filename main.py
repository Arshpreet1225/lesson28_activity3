class pair_element():
    def two_sum(self,nums,target):
        lookup={}
        for i,n in enumerate(nums):
            if target-n in lookup:
                return (lookup[target-n],i)
            lookup[n]=i
value=int(input("enter the sum for which you wanted the search:"))
print("index1=%d,index2=%d" % pair_element().two_sum((10,20,30,40,50,60,70),value))