class pet():
    def __init__(self,name,breed):

     self.name=name
     self.breed=breed
     
     
    def display(self):
       print( f'hi name of your pet is  {self.name} and breed of your pet is  {self.breed} ')
s1=pet('tommy','golden retiever')
s1.display()  

