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
                # CONTINUE FROM HERE

        dep_combo.grid(row=0,column=1,padx=2,pady=5,sticky=W)

        course_label=Label(current_course_frame,text="COURSE",font=("times new roman",12,"bold"),bg="white")
        course_label.grid(row=0,column=2,padx=10,sticky=W)

        course_combo=ttk.Combobox(current_course_frame,font=("times new roman",12,"bold"),state="readonly")
        course_combo["values"]=("SELECT COURSE","First year","Second year","Third year","Fourth year")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=2,pady=5,sticky=W)

        year_label=Label(current_course_frame,text="YEAR",font=("times new roman",12,"bold"),bg="white")
        year_label.grid(row=1,column=0,padx=10,sticky=W)

        year_combo=ttk.Combobox(current_course_frame,font=("times new roman",12,"bold"),state="readonly")
        year_combo["values"]=("SELECT YEAR","2022-23","2023-24","2024-25","2025-26")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=2,pady=5,sticky=W)

        sem_label=Label(current_course_frame,text="SEMESTER",font=("times new roman",12,"bold"),bg="white")
        sem_label.grid(row=1,column=2,padx=10,sticky=W)

        sem_combo=ttk.Combobox(current_course_frame,font=("times new roman",12,"bold"),state="readonly")
        sem_combo["values"]=("SELECT SEMESTER","1","2","3","4","5","6","7","8")
        sem_combo.current(0)
        sem_combo.grid(row=1,column=3,padx=2,pady=5,sticky=W)

        # CLASS STUDENT INFO FRAME
        class_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,
                               text="CLASS STUDENT INFORMATION",
                               font=("times new roman",12,"bold"))
        class_frame.place(x=10,y=170,width=710,height=300)

        # Labels and Entries (Left Side)

        studentId_label=Label(class_frame,text="Student ID:",font=("times new roman",12,"bold"),bg="white")
        studentId_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        studentId_entry=ttk.Entry(class_frame,width=20,font=("times new roman",12,"bold"))
        studentId_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        name_label=Label(class_frame,text="Student Name:",font=("times new roman",12,"bold"),bg="white")
        name_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        name_entry=ttk.Entry(class_frame,width=20,font=("times new roman",12,"bold"))
        name_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        class_label=Label(class_frame,text="Class Division:",font=("times new roman",12,"bold"),bg="white")
        class_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

        class_entry=ttk.Entry(class_frame,width=20,font=("times new roman",12,"bold"))
        class_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        roll_label=Label(class_frame,text="Roll No:",font=("times new roman",12,"bold"),bg="white")
        roll_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        roll_entry=ttk.Entry(class_frame,width=20,font=("times new roman",12,"bold"))
        roll_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        gender_label=Label(class_frame,text="Gender:",font=("times new roman",12,"bold"),bg="white")
        gender_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        gender_combo=ttk.Combobox(class_frame,font=("times new roman",12,"bold"),state="readonly",width=18)
        gender_combo["values"]=("Male","Female","Other")
        gender_combo.current(0)
        gender_combo.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        dob_label=Label(class_frame,text="DOB:",font=("times new roman",12,"bold"),bg="white")
        dob_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

        dob_entry=ttk.Entry(class_frame,width=20,font=("times new roman",12,"bold"))
        dob_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        email_label=Label(class_frame,text="Email:",font=("times new roman",12,"bold"),bg="white")
        email_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        email_entry=ttk.Entry(class_frame,width=20,font=("times new roman",12,"bold"))
        email_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)

        phone_label=Label(class_frame,text="Phone No:",font=("times new roman",12,"bold"),bg="white")
        phone_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)

        phone_entry=ttk.Entry(class_frame,width=20,font=("times new roman",12,"bold"))
        phone_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)

        address_label=Label(class_frame,text="Address:",font=("times new roman",12,"bold"),bg="white")
        address_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)

        address_entry=ttk.Entry(class_frame,width=20,font=("times new roman",12,"bold"))
        address_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)

        teacher_label=Label(class_frame,text="Teacher Name:",font=("times new roman",12,"bold"),bg="white")
        teacher_label.grid(row=4,column=2,padx=10,pady=5,sticky=W)

        teacher_entry=ttk.Entry(class_frame,width=20,font=("times new roman",12,"bold"))
        teacher_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W)

        # RADIO BUTTONS

        self.var_radio1=StringVar()
        radiobtn1=ttk.Radiobutton(class_frame,text="Take Photo Sample",
                                  variable=self.var_radio1,value="Yes")
        radiobtn1.grid(row=5,column=0)

        radiobtn2=ttk.Radiobutton(class_frame,text="No Photo Sample",
                                  variable=self.var_radio1,value="No")
        radiobtn2.grid(row=5,column=1)

        # BUTTON FRAME

        btn_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=10,y=480,width=710,height=80)

        save_btn=Button(btn_frame,text="Save",width=17,font=("times new roman",12,"bold"),
                        bg="blue",fg="white")
        save_btn.grid(row=0,column=0,padx=5,pady=5)

        update_btn=Button(btn_frame,text="Update",width=17,font=("times new roman",12,"bold"),
                          bg="blue",fg="white")
        update_btn.grid(row=0,column=1,padx=5,pady=5)

        delete_btn=Button(btn_frame,text="Delete",width=17,font=("times new roman",12,"bold"),
                          bg="blue",fg="white")
        delete_btn.grid(row=0,column=2,padx=5,pady=5)

        reset_btn=Button(btn_frame,text="Reset",width=17,font=("times new roman",12,"bold"),
                         bg="blue",fg="white")
        reset_btn.grid(row=0,column=3,padx=5,pady=5)

        photo_btn=Button(btn_frame,text="Take Photo Sample",width=35,
                         font=("times new roman",12,"bold"),bg="blue",fg="white")
        photo_btn.grid(row=1,column=0,columnspan=2,padx=5,pady=5)

        update_photo_btn=Button(btn_frame,text="Update Photo Sample",width=35,
                                font=("times new roman",12,"bold"),bg="blue",fg="white")
        update_photo_btn.grid(row=1,column=2,columnspan=2,padx=5,pady=5)

        # ================= RIGHT FRAME =================

        search_frame=LabelFrame(Right_frame,bd=2,bg="white",relief=RIDGE,
                                text="Search System",
                                font=("times new roman",12,"bold"))
        search_frame.place(x=10,y=10,width=700,height=80)

        search_label=Label(search_frame,text="Search By:",
                           font=("times new roman",12,"bold"),bg="red",fg="white")
        search_label.grid(row=0,column=0,padx=5)

        search_combo=ttk.Combobox(search_frame,font=("times new roman",12,"bold"),
                                  state="readonly",width=15)
        search_combo["values"]=("Select","Roll No","Phone","Student ID")
        search_combo.current(0)
        search_combo.grid(row=0,column=1,padx=5)

        search_entry=ttk.Entry(search_frame,width=20,font=("times new roman",12,"bold"))
        search_entry.grid(row=0,column=2,padx=5)

        search_btn=Button(search_frame,text="Search",width=12,
                          font=("times new roman",12,"bold"),bg="purple",fg="white")
        search_btn.grid(row=0,column=3,padx=5)

        showAll_btn=Button(search_frame,text="Show All",width=12,
                           font=("times new roman",12,"bold"),bg="purple",fg="white")
        showAll_btn.grid(row=0,column=4,padx=5)

        # TABLE FRAME

        table_frame=Frame(Right_frame,bd=2,bg="white",relief=RIDGE)
        table_frame.place(x=10,y=100,width=700,height=460)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame,
                columns=("dep","course","year","sem","id","name","div","roll","gender","dob","email","phone","address","teacher","photo"),
                xscrollcommand=scroll_x.set,
                yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        headings = ["Department","Course","Year","Semester","ID","Name","Division",
                    "Roll","Gender","DOB","Email","Phone","Address","Teacher","Photo"]

        for i,col in enumerate(self.student_table["columns"]):
            self.student_table.heading(col,text=headings[i])
            self.student_table.column(col,width=120)

        self.student_table["show"]="headings"
        self.student_table.pack(fill=BOTH,expand=1)



if __name__=="__main__":# Running the application
    root=Tk()# Creating the main window
    obj=Student(root)# Creating an instance of the Face_Recognition_System class
    root.mainloop()# Starting the main event loop of the application
