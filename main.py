class sums:
    def sum(self,tupple1,total):
        dict = {}
        sum = 0
        for i,value in enumerate(tupple1):
            sum = sum + value
            dict[i] = sum
            if sum >= total:
                print(f"the sum of {total} is reached by adding{dict}")
                print(f'the sum of {total} where the index number reaches {i}')
                break
tuple2 = (10,20,30,40,50,60,70,80)
obj = sums().sum(tuple2,100)      