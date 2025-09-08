import tkinter as tk\

class Motion:
    def __init__(self, root):
        self.root = root
        self.root.title("2D-Motion")
        self.root.geometry("600x400")

        self.screen_height = root.winfo_screenheight()
        self.screen_width = root.winfo_screenwidth()

        self.canvas = tk.Canvas(self.root, height= self.screen_height, width= self.screen_width)
        self.canvas.pack()

    def Motion(self):
        self.canvas.create_line(self.screen_width//2, 0, self.screen_width//2, self.screen_height
                                , self.screen_width//2, self.screen_height//2
                                , 0,self.screen_height//2, self.screen_width, self.screen_height//2)

        self.canvas.create_text(self.screen_width//2 - 10, self.screen_height//2 + 10, font= ("Times New Roman", 15), text= "O")

        y1 = self.screen_height//2 + 3
        y0 = self.screen_height//2 - 3
        for x in range(self.screen_width//2, self.screen_width,50):
            self.canvas.create_line(x, y0, x, y1)

        y1 = self.screen_height // 2 + 3
        y0 = self.screen_height // 2 - 3
        for x in range(self.screen_width // 2, 0, -50):
            self.canvas.create_line(x, y0, x, y1)

        x1 = self.screen_width//2 + 3
        x0 = self.screen_width//2 - 3
        for y in range(self.screen_height//2, self.screen_height, 30):
            self.canvas.create_line(x0, y, x1, y)

        x1 = self.screen_width // 2 + 3
        x0 = self.screen_width // 2 - 3
        for y in range(self.screen_height // 2, 0, -30):
            self.canvas.create_line(x0, y, x1, y)

if __name__ == "__main__":
    root = tk.Tk()
    motion = Motion(root).Motion()
    root.mainloop()
