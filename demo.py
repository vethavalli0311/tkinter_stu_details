import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import pymysql

def close_window():
    root.destroy()
class std():
    def __init__(self,root):
        self.root=root
        self.root.title("student record")
        self.width = self.root.winfo_screenwidth()
        self.height=self.root.winfo_screenheight()
        self.root.geometry(f"{self.width}x{self.height}+0+0")
        title=tk.Label(self.root,text="student record management system",bd=4,
                       relief="raised",bg="light green",font=("Elephant",40,"bold"))
        title.pack(side="top",fill="x")

        #option frame
        optFrame=tk.Frame(self.root,bd=5,relief="ridge",bg=self.clr(230,150,200))
        optFrame.place(width=self.width/3,height=self.height-180,x=50,y=100)

        addBtn=tk.Button(optFrame,command=self.addFrameFun,text="Add_Student",bd=3,relief="raised",bg="light gray",width=20,font=("Arial",20,"bold"))
        addBtn.grid(row=0,column=0,padx=30,pady=25)

        srcBtn=tk.Button(optFrame,command=self.searchFrameFun,text="search_student",bd=3,relief="raised",bg="light gray",width=20,font=("Arial",20,"bold"))
        srcBtn.grid(row=1,column=0,padx=30,pady=25)

        upBtn = tk.Button(optFrame,command=self.updFrameFun,text="update_record", bd=3, relief="raised", bg="light gray", width=20,
                          font=("Arial",20,"bold"))
        upBtn.grid(row=2, column=0, padx=30, pady=25)


        allBtn = tk.Button(optFrame,command=self.showAll, text="show_all", bd=3, relief="raised", bg="light gray", width=20,
                          font=("Arial",20,"bold"))
        allBtn.grid(row=3, column=0, padx=30, pady=25)

        delBtn = tk.Button(optFrame,command=self.delFrameFun, text="Remove_student", bd=3, relief="raised", bg="light gray", width=20,
                          font=("Arial",20,"bold"))
        delBtn.grid(row=4, column=0, padx=30, pady=25)

        #deltail Frame
        self.delFrame=tk.Frame(self.root,bd=5,relief="ridge",bg=self.clr(150,230,100))
        self.delFrame.place(width=self.width/2+50,height=self.height-180,x=self.width/3+100,y=100)

        lbl=tk.Label(self.delFrame,text="Record Details",font=("Arial",30,"bold"),bg=self.clr(150,230,120))
        lbl.pack(side="top",fill="x",)

        self.tabfun()

    def tabfun(self):
        tabFrame=tk.Frame(self.delFrame,bd=4,relief="sunken",bg="cyan")
        tabFrame.place(width=self.width/2,height=self.height-280,x=23,y=70)

        x_scroll=tk.Scrollbar(tabFrame,orient="horizontal")
        x_scroll.pack(side="bottom",fill="x")

        y_scroll=tk.Scrollbar(tabFrame,orient="vertical")
        y_scroll.pack(side="right",fill="y")

        self.table=ttk.Treeview(tabFrame,xscrollcommand=x_scroll.set,yscrollcommand=y_scroll.set,
                                columns=("roll","name","fname","sub","grade"))

        x_scroll.config(command=self.table.xview)
        y_scroll.config(command=self.table.yview)
        self.table.heading("roll",text="Roll_No")
        self.table.heading("name",text="Name")
        self.table.heading("fname",text="Father_name")
        self.table.heading("sub",text="subject")
        self.table.heading("grade",text="Grade")
        self.table["show"]="headings"
        self.table.pack(fill="both",expand=1)

    def addFrameFun(self):
        self.addFrame=tk.Frame(self.root,bd=5,relief="ridge",bg=self.clr(150,180,230))
        self.addFrame.place(width=self.width/3,height=self.height-180,x=self.width/2,y=100)

        rnbl=tk.Label(self.addFrame,text="Roll_no:",bg=self.clr(150,180,250),font=("arial",15,"bold"))
        rnbl.grid(row=0,column=0,padx=20,pady=25)
        self.rollno=tk.Entry(self.addFrame,width=18,font=("arial",15,"bold"),bd=3)
        self.rollno.grid(row=0,column=1,padx=10,pady=25)

        namelbl=tk.Label(self.addFrame,text="Name:",bg=self.clr(150,180,250),font=("arial",15,"bold"))
        namelbl.grid(row=1,column=0,padx=20,pady=25)
        self.name=tk.Entry(self.addFrame,width=18,font=("arial",15,"bold"),bd=3)
        self.name.grid(row=1,column=1,padx=10,pady=25)

        flbl = tk.Label(self.addFrame, text="F_Name:", bg=self.clr(150, 180, 250), font=("arial", 15, "bold"))
        flbl.grid(row=2, column=0, padx=20, pady=25)
        self.fname = tk.Entry(self.addFrame, width=18, font=("arial", 15, "bold"), bd=3)
        self.fname.grid(row=2, column=1, padx=10, pady=25)

        sublbl = tk.Label(self.addFrame, text="Subject:", bg=self.clr(150, 180, 250), font=("arial", 15, "bold"))
        sublbl.grid(row=3, column=0, padx=20, pady=25)
        self.sub = tk.Entry(self.addFrame, width=18, font=("arial", 15, "bold"), bd=3)
        self.sub.grid(row=3, column=1, padx=10, pady=25)

        glbl = tk.Label(self.addFrame, text="Grade:", bg=self.clr(150, 180, 250), font=("arial", 15, "bold"))
        glbl.grid(row=4, column=0, padx=20, pady=25)
        self.grade = tk.Entry(self.addFrame, width=18, font=("arial", 15, "bold"), bd=3)
        self.grade.grid(row=4, column=1, padx=10, pady=25)

        okbtn=tk.Button(self.addFrame,command=self.addfun,text="Enter",bd=3,relief="raised",font=("Arial",20,"bold"),width=20)
        okbtn.grid(row=5,column=0,padx=30,pady=25,columnspan=2)
        okbtn = tk.Button(self.addFrame, command=close_window, text="Exit", bd=2, relief="raised",
                          font=("Arial", 10, "bold"), width=5)
        okbtn.grid(row=8, column=0, padx=2, pady=2)

    def desAdd(self):
        self.addFrame.destroy()


    def addfun(self):
        rn=self.rollno.get()
        name = self.name.get()
        fname = self.fname.get()
        sub = self.sub.get()
        grade = self.grade.get()


        if rn and name and fname and sub and grade:
            rno=int(rn)
            try:
                self.dbfun()
                self.cur.execute("insert into students(rollno,name,fname,sub,grade) values(%s,%s,%s,%s,%s)",(rn,name,fname,sub,grade))
                self.con.commit()
                tk.messagebox.showinfo("success",f"students {name} with Roll_No.{rno}is Registered")
                self.desAdd()
                self.cur.execute("select * from students where rollno=%s",rn)
                row=self.cur.fetchone()
                self.table.delete(*self.table.get_children())
                self.table.insert('',tk.END,values=row)
                self.con.close()
            except Exception as e:
                tk.messagebox.showerror("Error",f"Error:{e}")
                self.desAdd()


        else:
            tk.messagebox.showerror("Error","Please  Fill all input file")

    def searchFrameFun(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="ridge", bg=self.clr(150, 180, 230))
        self.addFrame.place(width=self.width / 3, height=self.height - 350, x=self.width / 2, y=100)

        opbl = tk.Label(self.addFrame, text="select:", bg=self.clr(150, 180, 250), font=("arial", 15, "bold"))
        opbl.grid(row=0, column=0, padx=20, pady=25)
        self.option=ttk.Combobox(self.addFrame,width=17,values=("rollno","name","sub"),font=("Arial",15,"bold"))
        self.option.set("select option")
        self.option.grid(row=0,column=1,padx=10,pady=30)


        vallbl = tk.Label(self.addFrame, text="Value:", bg=self.clr(150, 180, 250), font=("arial", 15, "bold"))
        vallbl.grid(row=2, column=0, padx=20, pady=25)
        self.value = tk.Entry(self.addFrame, width=18, font=("arial", 15, "bold"), bd=3)
        self.value.grid(row=2, column=1, padx=10, pady=25)



        okbtn = tk.Button(self.addFrame, command=self.searchFun, text="Enter", bd=3, relief="raised",
                          font=("Arial", 20, "bold"), width=20)
        okbtn.grid(row=5, column=0, padx=30, pady=25, columnspan=2)

        okbtn = tk.Button(self.addFrame, command=close_window, text="Exit", bd=2, relief="raised",
                          font=("Arial", 10, "bold"), width=5)
        okbtn.grid(row=8, column=0, padx=2, pady=2)
    def searchFun(self):
        opt=self.option.get()
        val=self.value.get()

        if opt=="rollno" :
            rn=int(val)
            try:
                self.dbfun()
                self.cur.execute("select * from students where rollno=%s",rn)
                row=self.cur.fetchone()
                self.table.delete(*self.table.get_children())
                self.table.insert('',tk.END,values=row)
                self.desAdd()
                self.con.close()

            except Exception as e:
                tk.messagebox.showerror("Error", f"Error:{e}")
        else:
            try:
                self.dbfun()
                query=f"select * from students where {opt}=%s "
                self.cur.execute(query,(val))
                data=self.cur.fetchall()
                self.table.delete(self.table.get_children())

                for i in data:
                    self.table.insert('',tk.END,values=i)

                self.desAdd()
                self.con.close()
            except Exception as e:
                tk.messagebox.showerror("Error", f"Error:{e}")


    def dbfun(self):
        self.con=pymysql.connect(host="localhost",user="root",password="root" ,database="student")
        self.cur=self.con.cursor()

        self.cur=self.con.cursor()

    def updFrameFun(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="ridge", bg=self.clr(150, 180, 230))
        self.addFrame.place(width=self.width / 3, height=self.height - 300, x=self.width / 2, y=100)

        opbl = tk.Label(self.addFrame, text="select:", bg=self.clr(150, 180, 250), font=("arial", 15, "bold"))
        opbl.grid(row=0, column=0, padx=20, pady=25)
        self.option = ttk.Combobox(self.addFrame, width=17, values=( "name", "sub","grade"),
                                   font=("Arial", 15, "bold"))
        self.option.set("select option")
        self.option.grid(row=0, column=1, padx=10, pady=30)

        vallbl = tk.Label(self.addFrame, text="New_value:", bg=self.clr(150, 180, 250), font=("arial", 15, "bold"))
        vallbl.grid(row=1, column=0, padx=20, pady=25)
        self.value = tk.Entry(self.addFrame, width=18, font=("arial", 15, "bold"), bd=3)
        self.value.grid(row=1, column=1, padx=10, pady=25)

        rolllbl = tk.Label(self.addFrame, text="Roll_No:", bg=self.clr(150, 180, 250), font=("arial", 15, "bold"))
        rolllbl.grid(row=2, column=0, padx=20, pady=25)
        self.roll = tk.Entry(self.addFrame, width=18, font=("arial", 15, "bold"), bd=3)
        self.roll.grid(row=2, column=1, padx=10, pady=25)

        okbtn = tk.Button(self.addFrame, command=self.updFun, text="Enter", bd=3, relief="raised",
                          font=("Arial", 20, "bold"), width=20)
        okbtn.grid(row=3, column=0, padx=30, pady=25, columnspan=2)
        okbtn = tk.Button(self.addFrame, command=close_window, text="Exit", bd=2, relief="raised",
                          font=("Arial", 10, "bold"), width=5)
        okbtn.grid(row=8, column=0, padx=2, pady=2)


    def updFun(self):
        opt=self.option.get()
        val=self.value.get()
        rno=int(self.roll.get())

        try:
            self.dbfun()
            query=f"update students set {opt}=%s where rollno=%s"
            self.cur.execute(query,(val,rno))
            self.con.commit()
            tk.messagebox.showinfo("success",f"Record is updated for students with rollno.{rno}")
            self.desAdd()
            self.cur.execute("select * from students where rollno=%s",rno)
            row=self.cur.fetchone()
            self.table.delete(*self.table.get_children())
            self.table.insert('',tk.END,values=row)
            self.con.close()

        except Exception as e:
            tk.messagebox.showerror("Error", f"Error:{e}")

    def showAll(self):
        try:
            self.dbfun()
            self.cur.execute("select * from students")
            data=self.cur.fetchall()
            self.table.delete(*self.table.get_children())

            for i in data:
                self.table.insert('',tk.END,values=i)

                self.con.close()


        except Exception as e:
            tk.messagebox.showerror("Error", f"Error:{e}")

    def delFrameFun(self):
        self.addFrame = tk.Frame(self.root, bd=5, relief="ridge", bg=self.clr(150, 180, 230))
        self.addFrame.place(width=self.width / 3, height=self.height - 400, x=self.width / 2, y=100)

        rnbl = tk.Label(self.addFrame, text="Roll_no:", bg=self.clr(150, 180, 250), font=("arial", 15, "bold"))
        rnbl.grid(row=0, column=0, padx=20, pady=25)
        self.rollno = tk.Entry(self.addFrame, width=18, font=("arial", 15, "bold"), bd=3)
        self.rollno.grid(row=0, column=1, padx=10, pady=25)

        okbtn = tk.Button(self.addFrame, command=self.delFun, text="Enter", bd=3, relief="raised",
                          font=("Arial", 20, "bold"), width=20)
        okbtn.grid(row=5, column=0, padx=30, pady=25, columnspan=2)
        okbtn = tk.Button(self.addFrame, command=close_window, text="Exit", bd=2, relief="raised",
                          font=("Arial", 10, "bold"), width=5)
        okbtn.grid(row=8, column=0, padx=2, pady=2)

    def delFun(self):
        rno=int(self.rollno.get())


        try:

            self.dbFun()
            self.cur.execute("delete from students where rollno=%s",rno)
            self.con.commit()
            tk.messagebox.showinfo("success",f"students with rollno.{rno} is removed")
            self.con.close()
            self.desAdd()

        except Exception as e:
            tk.messagebox.showerror("Error", f"Error:{e}")

    def clr(self ,r,g,b):
        return (f"#{r:02x}{g:02x}{b:02x}")

root=tk.Tk()
obj=std(root)
root.mainloop()

