import tkinter as tk
import numpy as np

class Motion:
    def __init__(self, root):
        self.root = root
        self.root.title("2D-Motion")
        self.root.geometry("600x400")

        self.screen_height = root.winfo_screenheight()
        self.screen_width = root.winfo_screenwidth()

        self.canvas = tk.Canvas(self.root, height= self.screen_height, width= self.screen_width)
        self.canvas.pack()

        self.button = tk.Button(self.root, text= "Tap to start", command= self.start)
        self.button.place(x= self.screen_width-350, y= self.screen_height-400)

    def Motion(self):
        self.canvas.create_line(self.screen_width//2-200, 200, self.screen_width//2-200, self.screen_height
                                , self.screen_width//2-200, self.screen_height//2+200
                                , 0,self.screen_height//2+200, self.screen_width-200, self.screen_height//2+200)

        self.canvas.create_text(self.screen_width//2-200 - 10, self.screen_height//2+200 + 10, font= ("Times New Roman", 15), text= "O")

        y1 = self.screen_height//2+200 + 3
        y0 = self.screen_height//2+200 - 3
        for x in range(self.screen_width//2-200, self.screen_width-200,50):
            self.canvas.create_line(x, y0, x, y1)

        y1 = self.screen_height//2+200 + 3
        y0 = self.screen_height//2+200 - 3
        for x in range(self.screen_width//2-200, -200, -50):
            self.canvas.create_line(x, y0, x, y1)

        x1 = self.screen_width//2-200 + 3
        x0 = self.screen_width//2-200 - 3
        for y in range(self.screen_height//2+200, self.screen_height+200, 30):
            self.canvas.create_line(x0, y, x1, y)

        x1 = self.screen_width // 2-200 + 3
        x0 = self.screen_width // 2-200 - 3
        for y in range(self.screen_height // 2+200, 200, -30):
            self.canvas.create_line(x0, y, x1, y)

        for y in range(30, 361, 30):
            self.canvas.create_line(self.screen_width//2-200, self.screen_height//2+200 - y
            , self.screen_width//2-200 + 450, self.screen_height//2+200 - y, fill= "black", dash= (4, 2))

        self.canvas.create_text(self.screen_width//2-200 - 30, self.screen_height//2+200 - 360, fill= "purple", font= ("Times Nem Roman", 15), text= "19.80")
        self.canvas.create_text(self.screen_width//2-200 - 35, self.screen_height//2+200 - 380, fill= "red",font= ("Times Nem Roman", 15), text= "Radius")
        self.canvas.create_text(self.screen_width-200 - 150, self.screen_height//2+200 + 15, fill= "red", font= ("Times Nem Roman", 15), text= "Times(s)")

        for x in range(50, 451, 50):
            self.canvas.create_line(self.screen_width//2-200 + x, self.screen_height//2+200, self.screen_width//2-200 + x, 200, fill= "black", dash= (4, 2))
            if x%150 == 0:
                self.canvas.create_text(self.screen_width//2-200 + x, self.screen_height//2+200 + 15, font= ("Times Nem Roman", 15), text= f"{x//150}")

        self.t = np.linspace(0, 3, 500)
        self.r = 9.60*self.t - 1.00*self.t**2
        self.t = self.t*150
        self.r = self.r*(360/19.8)
        for i in range(len(self.t)-1):
            self.canvas.create_line(self.screen_width//2-200 + self.t[i], self.screen_height//2+200-self.r[i]
                                    ,self.screen_width//2-200 + self.t[i+1], self.screen_height//2+200 - self.r[i+1]
                                    , fill= "black")

        self.oval_id = self.canvas.create_oval(self.screen_width//2-200-7, self.screen_height//2+200-7, self.screen_width//2-200+7, self.screen_height//2+200+7, fill= "black" )
    def start(self, i = 0):
        if i < len(self.t):
            self.canvas.coords(self.oval_id, self.screen_width//2-200 + self.t[i]-7, self.screen_height//2+200 - self.r[i]-7
                               , self.screen_width//2-200 + self.t[i]+7, self.screen_height//2+200 - self.r[i]+7)
            self.canvas.after(10, self.start, i+1)
        else:
            self.canvas.coords(self.oval_id, self.screen_width//2-200 + self.t[0]-7, self.screen_height//2+200 - self.r[0]-7
                               , self.screen_width//2-200 + self.t[0]+7, self.screen_height//2+200 - self.r[0]+7)

if __name__ == "__main__":
    root = tk.Tk()
    motion = Motion(root).Motion()
    root.mainloop()
