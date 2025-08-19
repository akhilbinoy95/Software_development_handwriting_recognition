from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

from igui import IGui
from new_user import NewUser
from database_connector import LoginDatabase
from singelton_user_screen import Singelton_User_Screen



class Singelton_Register_Screen(IGui):
    __instance = None

    def __new__(cls):
        if (cls.__instance == None):
            cls.__instance = \
                super(Singelton_Register_Screen,cls).__new__(cls)
            cls.__instance.create_widget()
        return cls.__instance
        
    def create_widget(self):
        ## create tkinter object and set properties
        self.register_screen = Tk()
        self.register_screen.title("Registration Window")
        self.register_screen.geometry("1200x750")
        self.register_screen.resizable(False, False)
        
        # Background image
        self.bgimage = ImageTk.PhotoImage(Image.open('Image/backround.png'))
        self.bgimage_label = Label(self.register_screen,image=self.bgimage)
        self.bgimage_label.image = self.bgimage
        self.bgimage_label.pack()

        # First Name
        self.firstname_label = Label(self.register_screen,font=("times new roman", 20), text='First Name')
        self.firstname_label.place(x=550, y=150, width=250, height=40)
        self.user_firstname = Entry(self.register_screen,font=("times new roman", 20), bg="lightgray")
        self.user_firstname.place(x=800, y=150, width=250, height=40)

        # Last Name
        self.lastname_label = Label(self.register_screen,font=("times new roman", 20), text='Last Name')
        self.lastname_label.place(x=550, y=200, width=250, height=40)
        self.user_lastname = Entry(self.register_screen,font=("times new roman", 20), bg="lightgray")
        self.user_lastname.place(x=800, y=200, width=250, height=40)

        # Username
        self.username_label = Label(self.register_screen,font=("times new roman", 20), text='Username')
        self.username_label.place(x=550, y=250, width=250, height=40)
        self.username = Entry(self.register_screen,font=("times new roman", 20), bg="lightgray")
        self.username.place(x=800, y=250, width=250, height=40)

        # Email
        self.email_label = Label(self.register_screen,font=("times new roman", 20), text='Email')
        self.email_label.place(x=550, y=300, width=250, height=40)
        self.user_email = Entry(self.register_screen,font=("times new roman", 20), bg="lightgray")
        self.user_email.place(x=800, y=300, width=250, height=40)

        # Password
        self.password_label = Label(self.register_screen,font=("times new roman", 20), text='Password')
        self.password_label.place(x=550, y=350, width=250, height=40)
        self.password = Entry(self.register_screen,font=("times new roman", 20), bg="lightgray")
        self.password.place(x=800, y=350, width=250, height=40)

        # Confirm Password
        self.conpassword_label = Label(self.register_screen,font=("times new roman", 20), text='Confirm Password')
        self.conpassword_label.place(x=550, y=400, width=250, height=40)
        self.conpassword = Entry(self.register_screen,font=("times new roman", 20), bg="lightgray")
        self.conpassword.place(x=800, y=400, width=250, height=40)

        # Register button
        self.register_btn = Button(self.register_screen,text="Register",command=self.register,
                                   font=("times new roman", 15), bg="lightblue", bd=2, width=12, height=2)
        self.register_btn.place(x=850, y=550)
## define getters
    def get_username(self):
        return self.username.get()
    def get_password(self):
        return self.password.get()
    def get_user_firstname(self):
        return self.user_firstname.get()
    def get_user_lastname(self):
        return self.user_lastname.get()
    def get_user_email(self):
        return self.user_email.get()
    def get_conpassword(self):
        return self.conpassword.get()
## create a new user from entry 
    def create_new_user(self):
        new_user = NewUser(
            self.get_username(),
            self.get_password(),
            self.get_user_firstname(),
            self.get_user_lastname(),
            self.get_user_email(),
            self.get_conpassword(),
        )
        return new_user
## check empty fields
    def check_empty_fields(self):
        if any(value=="" for value in \
               self.create_new_user().get_user_data().values()):
            messagebox.showerror("Error", "All fields are required.")
            return True
        else:
            return False
## check matching password
    def password_matched(self):
        if self.create_new_user().get_user_passw() != \
            self.create_new_user().get_confirmed_passw():
            messagebox.showerror("Error", "Passwords don't match.")
            return False
        else:
            return True
        
## check for existing username
    def username_exists(self):
        if LoginDatabase.is_existing_user_name(self.get_username()):
            messagebox.showerror("Error", "User already exists. Please try another username.")
            return True
        else:
            return False
## register new user to database:
    def register(self):
        try:
            if not self.check_empty_fields() and self.password_matched()\
            and not self.username_exists():
                LoginDatabase.upload_data(self.create_new_user())
                messagebox.showinfo("OK","You are registered.")
                username = self.get_username()
                self.register_screen.destroy()
                Singelton_User_Screen().set_username_label(username)
                

        except Exception as e:
            messagebox.showerror("Error", str(e))
            
