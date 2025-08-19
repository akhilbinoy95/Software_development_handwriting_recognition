from tkinter import Tk, Canvas, Button, Label, Entry
from PIL import Image, ImageTk, ImageGrab
import cv2
import os, sys
import numpy as np
import tensorflow as tf
from igui import IGui
from image_preprocess import ImagePreprocess
from result import Results


class Singelton_User_Screen(IGui):
    __instance = None
    username = None

    def __new__(cls):
        if (cls.__instance == None):
            cls.__instance = super(Singelton_User_Screen,cls).__new__(cls)
            cls.__instance.create_widget()
            
            return cls.__instance
       

    def create_widget(self):
        self.user_screen = Tk()
        self.user_screen.title("Welcome")
        self.user_screen.geometry("1200x750")
        self.user_screen.resizable(False, False)

        # Background image
        self.bg_image = ImageTk.PhotoImage(Image.open('Image/backround.png'))
        self.bg_label = Label(self.user_screen, image=self.bg_image)
        self.bg_label.image = self.bg_image
        self.bg_label.pack()

        # welcome title username of the user
        self.username_label = Label(self.user_screen,font=("times new roman", 20) ,bg="lightgray")
        self.username_label.place(x=20, y=0, width=1050, height=40)

        # Predict button
        self.logout_button = Button(self.user_screen,width=20,command=self.logout, height=2, text='Logout')
        self.logout_button.place(x=1050, y=0)

        # Canvas for drawing
        self.canvas = Canvas(self.user_screen,width=1000, height=300, background='white', cursor='hand2')
        self.canvas.place(x=100, y=50)

        # Clear button
        self.clear_button = Button(self.user_screen,width=60, height=2, text='Clear',command=lambda:[self.clear_canvas(),self.clear_labels()])
        self.clear_button.place(x=150, y=400)

        # Predict button
        self.predict_button = Button(self.user_screen,width=60,command=self.print_results, height=2, text='Predict')
        self.predict_button.place(x=635, y=400)

        # Your prediction label
        self.your_prediction_label = Label(self.user_screen,font=("times new roman", 20), bg="lightgray")
        self.your_prediction_label.place(x=200, y=500, width=800, height=40)

        # Leap year info entry
        self.leap_year_info_entry = Label(self.user_screen,font=("times new roman", 20), bg="lightgray")
        self.leap_year_info_entry.place(x=200, y=550, width=800, height=40)

        # Year info entry
        self.year_info_entry = Label(self.user_screen,font=("times new roman", 20), bg="lightgray")
        self.year_info_entry.place(x=200, y=600, width=800, height=40)

        # Binding mouse events
        self.canvas.bind('<Button-1>', self.get_start_position)
        self.canvas.bind('<B1-Motion>', self.draw_line)

    def set_username_label(self,username):
        self.username_label.configure(text="Welcome "+ username + " !")

    def get_start_position(self, event):
        self.current_x = event.x
        self.current_y = event.y

    def draw_line(self, event):
        self.canvas.create_line((self.current_x, self.current_y, event.x, event.y),
                                width=15, fill='black', capstyle='round', smooth=True)
        self.current_x = event.x
        self.current_y = event.y

    def clear_canvas(self):
        self.canvas.delete('all')
    
    def clear_labels(self):
        self.your_prediction_label.configure(text="")
        self.leap_year_info_entry.configure(text="")
        self.year_info_entry.configure(text="")
    
    def save_canvas_as_image(self):
            x = self.canvas.winfo_rootx()
            y = self.canvas.winfo_rooty()
            width = x + self.canvas.winfo_width()
            height = y + self.canvas.winfo_height()
            ImageGrab.grab(bbox=(x, y, width, height)).save('Image/currentimage.png')
            
    def read_current_image(self):
        self.save_canvas_as_image()
        image = cv2.imread('Image/currentimage.png')
        return image
    
    def process_image(self):
        dilated_image = ImagePreprocess.dilate_Image(self.read_current_image())
        contours = ImagePreprocess.get_Contours(dilated_image)
        ImagePreprocess.save_Contors(contours,self.read_current_image())


    def predict_numbers(self):
        self.process_image()
        prediction = []
        x= os.listdir("temp/")
        for image in x:
            image= cv2.imread("temp/"+image)[:,:,0]
            image= cv2.resize(image,(28,28),interpolation=cv2.INTER_AREA)
            image=np.invert(np.array([image])) 
            model = tf.keras.models.load_model("model/digit_rec.model")
            predict = model.predict(image)
            prediction.append(str(np.argmax(predict)))  
        return ''.join(prediction)
    
    def get_results(self):
        prediction = self.predict_numbers()
        result = Results(prediction)
        if result.is_valid_year():
            leapyear = result.is_leap_year()
            year_info = result.is_present_future_past_year()
            return prediction,leapyear,year_info
        else:
            leapyear= " is not valid year."
            year_info = " "
            return prediction,leapyear,year_info
    
    def print_results(self):
        prediction,leapyear,year_info= \
        self.get_results()
        self.your_prediction_label.configure(text=prediction)
        self.leap_year_info_entry.configure(text=leapyear)
        self.year_info_entry.configure(text=year_info)

    def logout(self):
        os.execv(sys.executable, [os.path.basename(sys.executable)] + sys.argv)
 
        
        
        
# if __name__ == "__main__":
#     Singelton_User_Screen().user_screen.mainloop()

