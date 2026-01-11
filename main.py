class robot:
    
    def __init__(self, name):
        self.name=name

tom=robot("Tom")
jerry=robot("Jerry")  

print("My name is {}".format(tom.name))
print("My name is {}".format(jerry.name))