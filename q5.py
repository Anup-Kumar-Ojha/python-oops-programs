# Write a Python program to create an Image class with attributes imageWidth,
# imageHeight, and colorCode. The class should include a constructor (__init__) to
# initialize these values, setter methods to update them, getter methods to retrieve them,
# and an overridden __str__ method to display the image details in a readable format.
# Create two objects of the Image class, one using a default constructor and another
# using a parameterized constructor, and print the details of both objects.

class Image:
    def __init__(self, imageWidth=0,imageHeight=0,colorCode=None):
        self.imageWidth=imageWidth
        self.imageHeight=imageHeight
        self.colorcode=colorCode
    def get_imageWidth(self):
       return self.imageWidth
    def get_imageHeight(self):
        return self.imageHeight
    def get_colorCode(self):
        return self.colorcode
    def set_imageWidth(self,imageWidth):
         self.imageWidth=imageWidth
    def set_imageHeight(self,imageHeight):
        self.imageHeight=imageHeight
    def set_colorCode(self,colorCode):
        self.colorcode=colorCode
    def __str__(self):
        return (f'Image width={self.imageWidth}\nImage Height={self.imageHeight}\nColor Code={self.colorcode}')
    
# Image using default constructor
img1=Image()
# Image using paramatrized constructor
img2=Image(1920, 1080, "RGB")
print('Detail of first Image:\n',img1)
print('Detail of second Image:\n',img2)