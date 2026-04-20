from tkinter import *
from pygame import *
from tkinter import messagebox
from random import *
from PIL import ImageTk, Image

        
class Jeu(Tk):

        def __init__(self):
                super().__init__()
                #self.NB_WAGONS = # ???
                #self.NB_JOUEURS = # ???
                #self.NB_ACTIONS = # max 4 ?
                #self.NB_TOURS = # Nombre max de tours
                #self.NERVOSITE = proba : si basse faible chance de se deplacer, si haute forte chance de se déplacer 

                img = ImageTk.PhotoImage(Image.open("t.png"))
                l = Label(image = img)
                
                self.plateau = Plateau(self,width=1200,height=700)
                self.plateau.grid(row = 0, column = 0)
                frame_btn = Frame(self,width = 200, height = 700, bg="brown")
                frame_btn.grid(row = 0, column = 1)
                self.title('ZZCCMT')
                
                self.btn_monter = Button(frame_btn,text = "Monter", fg = 'black',command= self.monter, width= 10, highlightbackground='white')
                self.btn_monter.place(x = 50, y = 100)

                self.btn_entrer = Button(frame_btn,text = "Entrer", fg = 'black',command= self.entrer, width= 10, highlightbackground='white')
                self.btn_entrer.place(x = 50, y = 150)

                self.btn_voler = Button(frame_btn,text = "Voler", fg = 'black',command= self.voler, width= 10, highlightbackground='white')
                self.btn_voler.place(x = 50, y = 200)

                self.btn_tirer = Button(frame_btn,text = "Tirer", fg = 'black', width= 10, highlightbackground='white')
                self.btn_tirer.place(x = 50, y = 250)

                self.btn_quitter = Button(frame_btn,text = "Quitter", fg = 'black',command = self.quitter, width= 10, highlightbackground='white')
                self.btn_quitter.place(x = 50, y = 650)

                self.btn_AntiTEST = Button(frame_btn,text = "VISIBLE", fg = 'black',command = self.AntiTEST, width= 10, highlightbackground='white')
                self.btn_AntiTEST.place(x = 50, y = 350)

                Grid.rowconfigure(self,0,weight=1)
                Grid.columnconfigure(self,1,weight=1)
                Grid.columnconfigure(self,0,weight=1)
                Grid.rowconfigure(self,1,weight=1)

                self.bind("<Escape>", lambda event: self.quitter())


        def monter(self):
                self.plateau.configure(bg='green')
                self.btn_monter['state'] = DISABLED
                self.btn_entrer['state'] = DISABLED
            
        def entrer(self):
                self.plateau.configure(bg='lime')
                self.btn_entrer['state'] = DISABLED
                self.btn_monter['state'] = DISABLED

        def voler(self):
                a = randint(1,100)
                messagebox.showinfo(None,"Vous avez volé "+str(a)+" pièces d'or")

        def tirer():
                pass

        def quitter(self):
                confirm = messagebox.askyesno("Confirmation",
                                              "Etes vous sûr ?")
                if confirm == True:
                    self.destroy()

        def AntiTEST(self):
                self.plateau.configure(bg='ivory')
                self.btn_monter['state'] = NORMAL
                self.btn_entrer['state'] = NORMAL
                self.btn_voler['state'] = NORMAL
                self.btn_tirer['state'] = NORMAL
                
class Plateau(Frame):
    
    #Constructeur 
    def __init__(self,fenetre : Tk, width, height):
        img = ImageTk.PhotoImage(Image.open("t.png"))
        l = Label(image = img)
        super().__init__(fenetre,width = img.width(),height = img.height())


        
app=Jeu()
app.resizable(False,False)
app.mainloop() 
