from tkinter import * # Importing the Tkinter library for GUI development
from tkinter import ttk # Importing the themed Tkinter widgets
from PIL import Image, ImageTk # Importing PIL for image handling(pip install Pillow)


class Face_Recognition_System: # Defining the main class for the Face Recognition System GUI
        def __init__(self,root): # Initializing the class with the root window
                self.root=root # Assigning the root window to an instance variable
                self.root.geometry("1530x790+0+0") # Setting the geometry of the window
                self.root.title("Face Recognition System") # Setting the title of the window
#FIRST IMAGE
                img=Image.open(r"D:\FACIAL RECOGNITION SYSTEM\AI PHOTOS\Intelligence.jpg") # Opening an image file
                img = img.resize((500,130), Image.LANCZOS)# Resizing the image to fit the window
                self.photoimg=ImageTk.PhotoImage(img) # Converting the image to a PhotoImage object
                f_lbl=Label(self.root,image=self.photoimg) # Creating a label to hold the image
                f_lbl.place(x=0,y=0,width=500,height=130) # Placing the label in the window
                
#SECOND IMAGE
                img1=Image.open(r"D:\FACIAL RECOGNITION SYSTEM\AI PHOTOS\images.JFIF") # Opening an image file
                img1 = img1.resize((500,130), Image.LANCZOS)# Resizing the image to fit the window
                self.photoimg1=ImageTk.PhotoImage(img1) # Converting the image to a PhotoImage object
                f_lbl=Label(self.root,image=self.photoimg1) # Creating a label to hold the image
                f_lbl.place(x=500,y=0,width=550,height=130) # Placing the label in the window
#THIRD IMAGE

                img2=Image.open(r"D:\FACIAL RECOGNITION SYSTEM\AI PHOTOS\Artificial2.jpg") # Opening an image file
                img2 = img2.resize((500,130), Image.LANCZOS)# Resizing the image to fit the window
                self.photoimg2=ImageTk.PhotoImage(img2) # Converting the image to a PhotoImage object
                f_lbl=Label(self.root,image=self.photoimg2) # Creating a label to hold the image
                f_lbl.place(x=1000,y=0,width=550,height=130) # Placing the label in the window


#BACKGROUND IMAGE
                img3=Image.open(r"D:\FACIAL RECOGNITION SYSTEM\AI PHOTOS\Artificial.jpg") # Opening an image file
                img3 = img3.resize((1530,710), Image.LANCZOS)# Resizing the image to fit the window
                self.photoimg3=ImageTk.PhotoImage(img3) # Converting the image to a PhotoImage object
                bg_img=Label(self.root,image=self.photoimg3) # Creating a label to hold the background image
                bg_img.place(x=0,y=130,width=1530,height=710) # Placing the label in the window

                title_lbl=Label(bg_img,text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",font=("times new roman",35,"bold"),bg="white",fg="darkblue") # Creating a title label
                title_lbl.place(x=0,y=0,width=1530,height=45) # Placing the title label in the window


 # STUDENTS DETAILS BUTTON
                b1_1=Button(bg_img,text="STUDENTS DETAILS",cursor="hand2",font=("times new roman",18,"bold"),bg="lightblue",fg="Black") # Creating a button for face recognition
                b1_1.place(x=100,y=150,width=300,height=40) # Placing the button in the window
#DETECT FACE BUTTON
                b1_1=Button(bg_img,text="FACE DETECTION",cursor="hand2",font=("times new roman",18,"bold"),bg="lightblue",fg="Black") # Creating a button for face detection
                b1_1.place(x=500,y=150,width=300,height=40) # Placing the button in the window
#ATTENDANCE BUTTON 
                b1_1=Button(bg_img,text="ATTENDANCE",cursor="hand2",font=("times new roman",18,"bold"),bg="lightblue",fg="Black") # Creating a button for attendance
                b1_1.place(x=900,y=150,width=300,height=40) # Placing the button in the window
#HELP DESK BUTTON
                b1_1=Button(bg_img,text="HELP DESK",cursor="hand2",font=("times new roman",18,"bold"),bg="lightblue",fg="Black") # Creating a button for help desk
                b1_1.place(x=1300,y=150,width=200,height=40) # Placing the button in the window
#TRAIN DATA BUTTON
                b1_1=Button(bg_img,text="TRAIN DATA",cursor="hand2",font=("times new roman",18,"bold"),bg="lightblue",fg="Black") # Creating a button for training data
                b1_1.place(x=350,y=250,width=300,height=40) # Placing the button in the window
#PHOTO BUTTON
                b1_1=Button(bg_img,text="PHOTO GALLERY",cursor="hand2",font=("times new roman",18,"bold"),bg="lightblue",fg="Black") # Creating a button for photo gallery
                b1_1.place(x=700,y=250,width=300,height=40) # Placing the button in the window  
#DEVELOPER BUTTON
                b1_1=Button(bg_img,text="DEVELOPER",cursor="hand2",font=("times new roman",18,"bold"),bg="lightblue",fg="Black") # Creating a button for developer information
                b1_1.place(x=100,y=250,width=200,height=40) # Placing the button in the window
#EXIT BUTTON
                b1_1=Button(bg_img,text="EXIT",cursor="hand2",font=("times new roman",18,"bold"),bg="lightblue",fg="Black") # Creating a button to exit the application
                b1_1.place(x=1100,y=250,width=200,height=40) # Placing the button in the window 
                
if __name__=="__main__":# Running the application
    root=Tk()# Creating the main window
    obj=Face_Recognition_System(root)# Creating an instance of the Face_Recognition_System class
    root.mainloop()# Starting the main event loop of the applicationc