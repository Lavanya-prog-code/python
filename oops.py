class calculator:

    def add(self,a,b):
        print(a+b)
    def sub(self,a,b):
        print(a-b)
    def describe(self):
         print(clc1.id,clc1.manf_date)



clc1=calculator()
clc2=calculator()
clc3=calculator()

clc3.add(2,3)

clc1.id=1234
clc1.manf_date="0_sept"
clc1.mrp=400

clc2.manf_date="1_sept"




clc1.describe()
clc2.describe()