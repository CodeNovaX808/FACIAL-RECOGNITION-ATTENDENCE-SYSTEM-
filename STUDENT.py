from tkinter import * # Importing the Tkinter library for GUI development
from tkinter import ttk # Importing the themed Tkinter widgets
from PIL import Image, ImageTk # Importing PIL for image handling(pip install Pillow)


class Student: # Defining the main class for the Face Recognition System GUI
 def __init__(self,root): # Initializing the class with the root window
        self.root=root # Assigning the root window to an instance variable
        self.root.geometry("1530x790+0+0") # Setting the geometry of the window
        self.root.title("Face Recognition System") # Setting the title of the window

        img=Image.open(r"D:\FACIAL RECOGNITION SYSTEM\AI PHOTOS\c1.jpg") # Opening an image file
        img = img.resize((500,130), Image.LANCZOS)# Resizing the image to fit the window
        self.photoimg=ImageTk.PhotoImage(img) # Converting the image to a PhotoImage object
        f_lbl=Label(self.root,image=self.photoimg) # Creating a label to hold the image
        f_lbl.place(x=0,y=0,width=500,height=130) # Placing the label in the window
        
        #SECOND IMAGE
        img1=Image.open(r"D:\FACIAL RECOGNITION SYSTEM\AI PHOTOS\c2.jpg") # Opening an image file
        img1 = img1.resize((500,130), Image.LANCZOS)# Resizing the image to fit the window
        self.photoimg1=ImageTk.PhotoImage(img1) # Converting the image to a PhotoImage object
        f_lbl=Label(self.root,image=self.photoimg1) # Creating a label to hold the image
        f_lbl.place(x=500,y=0,width=550,height=130) # Placing the label in the window
        #THIRD IMAGE

        img2=Image.open(r"D:\FACIAL RECOGNITION SYSTEM\AI PHOTOS\c3.jpg") # Opening an image file
        img2 = img2.resize((500,130), Image.LANCZOS)# Resizing the image to fit the window
        self.photoimg2=ImageTk.PhotoImage(img2) # Converting the image to a PhotoImage object
        f_lbl=Label(self.root,image=self.photoimg2) # Creating a label to hold the image
        f_lbl.place(x=1000,y=0,width=550,height=130) # Placing the label in the window
        #BACKGROUND IMAGE
        img3=Image.open(r"D:\FACIAL RECOGNITION SYSTEM\AI PHOTOS\background.jpg") # Opening an image file
        img3 = img3.resize((1530,710), Image.LANCZOS)#                  Resizing the image to fit the window
        self.photoimg3=ImageTk.PhotoImage(img3) # Converting the image to a PhotoImage object
        bg_img=Label(self.root,image=self.photoimg3) # Creating a label to hold the background image
        bg_img.place(x=0,y=130,width=1530,height=710) # Placing the label in the window                                  
        title_lbl=Label(bg_img,text="STUDENT MANAGEMENT SYSTEM ",font=("times new roman",35,"bold"),bg="white",fg="black") # Creating a title label
        title_lbl.place(x=0,y=0,width=1530,height=45) # Placing the title label in the window

        
        mainframe=Frame(bg_img,bd=2,bg="white") # Creating a main frame to hold the content
        mainframe.place(x=20,y=55,width=1480,height=600) # Placing the main frame in the window 

        # left label frame
        Left_frame=LabelFrame(mainframe,bd=2,bg="white",relief=RIDGE,text="STUDENT DETAILS",font=("times new roman",12,"bold")) # Creating a left label frame for student details
        Left_frame.place(x=10,y=10,width=730,height=580) # Placing the left label frame in the main frame    

        #current course frame
        current_course_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="CURRENT COURSE",font=("times new roman",12,"bold")) # Creating a label frame for current course details
        current_course_frame.place(x=10,y=10,width=710,height=150) # Placing the current course frame in the left label frame   
        dep_label=Label(current_course_frame,text="DEPARTMENT",font=("times new roman",12,"bold"),bg="white") # Creating a label for department
        dep_label.grid(row=0,column=0,padx=10,sticky=W) # Placing the department label in the current course frame
        dep_combo=ttk.Combobox(current_course_frame,font=("times new roman",12,"bold"),state="readonly") # Creating a combobox for department selection
        dep_combo["values"]=("SELECT DEPARTMENT","COMPUTER","IT","CIVIL","MECHANICAL") # Setting the values for the department combobox
        dep_combo.current(0) # Setting the default value for the department combobox            
         

         # right label frame
        Right_frame=LabelFrame(mainframe,bd=2,bg="white",relief=RIDGE,text="STUDENT DETAILS",font=("times new roman",12,"bold")) # Creating a right label frame for student details
        Right_frame.place(x=750,y=10,width=720,height=580) # Placing the right label frame in the main frame



if __name__=="__main__":# Running the application
    root=Tk()# Creating the main window
    obj=Student(root)# Creating an instance of the Face_Recognition_System class
    root.mainloop()# Starting the main event loop of the application