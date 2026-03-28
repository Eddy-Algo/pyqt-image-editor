from PIL import Image, ImageFilter

class ImageEditor():
    def __init__(self):
        self.image = None
        self.changed = list()
        self.file_name = None

    def load_image(self, file_name):
        try:
            self.image = Image.open(f"./images/{file_name}")
            self.file_name = file_name
        except:
            print(f"[ERROR]: Could not load the image at: {file_name}")
    
    def do_left(self):
        '''
            Turn the image to the left
        '''
        self.image = self.image.transpose(Image.ROTATE_90)
        self.save_image()

    def do_right(self):
        '''
            Turn the image to the right
        '''
        self.image = self.image.transpose(Image.ROTATE_270)
        self.save_image()

    def do_flip(self):
        '''
            Flip the image (mirror)
        '''
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.save_image()

    def do_sharpen(self):
        '''
            Sharpen the image
        '''
        self.image = self.image.filter(ImageFilter.SHARPEN)
        self.save_image()

    def do_bw(self):
        '''
            Convert image to the black/white version
        '''
        self.image = self.image.convert("L")
        self.save_image()
    
    def save_image(self):
        '''
           Save the current image to the output folder
        '''
        self.image.save(f"./output/{self.file_name}")

# Testing        
if __name__ == "__main__": 
    image_editor = ImageEditor()
    image_editor.load_image("1.jpg")    
    image_editor.do_bw()

