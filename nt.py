class NBA():
    Name = ""
    Team = ""
    def __init__(self):
        print("NBA teams")
    def GetInput(self,TM):
        self.Name = input("Name a Basketball Player on the "+TM)
        self.Team = TM
    def Display(self):    
        print(self.Team)
        print(self.Name)




LL = NBA()
GSW = NBA()
    
LL.GetInput("LA Lakers ")
GSW.GetInput("Golden State Warriors ")

LL.Display()
GSW.Display()