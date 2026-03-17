class Car:
   #constructor 
    
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
        
    
     #method
    def drive(self):
        print(self.brand, f'is my dream car and {self.color} in color')

      #create object

car1=Car('Bmw','white')
car1.drive()
car1=Car('Lexus','brown')   
car1.drive()
    
#Create a class called fruits,it should have three attrinutes,type,color,price,
# a method called display(),then instance of that class(object)    
#print it 6 times

class Fruits:

    
    def __init__( self,type,color,price):
        self.type=type
        self.color=color
        self.price=price

 #method
    
    def display(self): 

        print(self.type,f'is my best fruit and {self.color} in color @ {self.price} ksh/=') 
    

   #create object
fruit1=Fruits('mango','yellow','10') 
fruit1.display()  

fruit1=Fruits('watermelon','red','20')
fruit1.display()
fruit1=Fruits('avocado','green','25')
                    
