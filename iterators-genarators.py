class range_iterator():

    def __int__(self,start_value,end_value):
        self.curr_value=start_value
        self.limit=end_value
      

        def __iter__(self):
            return self
        def __next__(self):

            if self.curr_value>self.limit:
                raise StopIteration
            
            temp=self.curr_value
            self.curr_value +=1
            return temp
        



0
        








        



