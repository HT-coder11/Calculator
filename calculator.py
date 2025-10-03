# 1 - Import packages, libraries 
import pygame, pygwidgets, sys


# 2 - Define constants 
BLUE_GEEN = (127, 255, 212)
WHITE = (255,255,255)
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 800
FPS = 40
 
# 3 - Initialise the world
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()

# 4 - Load assets - Images/Sounds

# 5 - Initialise Variables

CalcTitle = pygwidgets.DisplayText(window, (48, 50), "CALCULATOR",  fontName= "bodoni", fontSize= 60)


button1 = pygwidgets.TextButton(window, (30,300), "1", width=90,height=90,fontSize= 20, fontName="impact")
button2 = pygwidgets.TextButton(window, (135,300), "2", width=90,height=90,fontSize= 20, fontName="impact")
button3 = pygwidgets.TextButton(window, (240,300), "3", width=90,height=90,fontSize= 20, fontName="impact")
button4 = pygwidgets.TextButton(window, (30,400), "4", width=90,height=90,fontSize= 20, fontName="impact")
button5 = pygwidgets.TextButton(window, (135,400), "5", width=90,height=90,fontSize= 20, fontName="impact")
button6 = pygwidgets.TextButton(window, (240,400), "6", width=90,height=90,fontSize= 20, fontName="impact")
button7 = pygwidgets.TextButton(window, (30,500), "7", width=90,height=90,fontSize= 20, fontName="impact")
button8 = pygwidgets.TextButton(window, (135,500), "8", width=90,height=90,fontSize= 20, fontName="impact")
button9 = pygwidgets.TextButton(window, (240,500), "9", width=90,height=90,fontSize= 20, fontName="impact")
buttonAdd = pygwidgets.TextButton(window, (345,300), "+", width=90,height=90,fontSize= 40, fontName="impact")
buttonMinus = pygwidgets.TextButton(window, (345,400), "–", width=90,height=90,fontSize= 50, fontName="impact")
buttonMulti = pygwidgets.TextButton(window, (345,500), "×", width=90,height=90,fontSize= 40, fontName="impact")
buttonDivide = pygwidgets.TextButton(window, (135,600), "/", width=90,height=90,fontSize= 30, fontName="impact")
button0 = pygwidgets.TextButton(window, (30,600), "0", width=90,height=90,fontSize= 20, fontName="impact")
buttonEqual = pygwidgets.TextButton(window, (345,600), "=", width=90,height=90,fontSize= 30, fontName="impact")
buttonAC = pygwidgets.TextButton(window, (240,600), "AC", width=90, height=90,fontSize=20, fontName="impact")
displayArea = pygwidgets.DisplayText(window, (30,200), "", width=405, fontSize=100, backgroundColor= WHITE, height=90, justified="right")
item = ""
result = 0

# 6 - Look forever
while True:

    # 7 - check and handle for events
    for event in pygame.event.get():

        # Clicked the close button? Quit pygame and end program 
        if event.type == pygame.QUIT:           
            pygame.quit()  
            sys.exit()
        
        if button0.handleEvent(event):
            item = f"{item}0"
            displayArea.setValue(item)
            
        if button1.handleEvent(event):
            item = f"{item}1"
            displayArea.setValue(item)

        if button2.handleEvent(event):
            item = f"{item}2"
            displayArea.setValue(item)

        if button3.handleEvent(event):
            item = f"{item}3"
            displayArea.setValue(item)


        if button4.handleEvent(event):
            item = f"{item}4"
            displayArea.setValue(item)


        if button5.handleEvent(event):
            item = f"{item}5"
            displayArea.setValue(item)


        if button6.handleEvent(event):
            item = f"{item}6"
            displayArea.setValue(item)


        if button7.handleEvent(event):
            item = f"{item}7"
            displayArea.setValue(item)


        if button8.handleEvent(event):
            item = f"{item}8"
            displayArea.setValue(item)


        if button9.handleEvent(event):
            item = f"{item}9"
            displayArea.setValue(item)
       

        if buttonAdd.handleEvent(event):
            item = f"{item}+"
            displayArea.setValue(item)


        if buttonMinus.handleEvent(event):
            item = f"{item}-"
            displayArea.setValue(item)


        if buttonMulti.handleEvent(event):
            item = f"{item}*"
            displayArea.setValue(item)


        if buttonDivide.handleEvent(event):
            item = f"{item}/"
            displayArea.setValue(item)

        if buttonEqual.handleEvent(event):
            try:
                result = eval(item)
                displayArea.setValue(str(result))
                item = str(result)
            except Exception as e:
                displayArea.setValue("ERROR :(")
                item = ""

        if buttonAC.handleEvent(event):
            displayArea.setValue("")
            item = ""
    
       


    # 8 - Do any "per frame" actions


    # 9 - Clear the window 
    window.fill(BLUE_GEEN)

    # 10 - Draw all window elements
    CalcTitle.draw()
    button1.draw()
    button2.draw()
    button3.draw()
    button4.draw()
    button5.draw()
    button6.draw()
    button7.draw()
    button8.draw()
    button9.draw()
    buttonAdd.draw()
    buttonMinus.draw()
    buttonMulti.draw()
    buttonDivide.draw()
    button0.draw()
    buttonEqual.draw()
    displayArea.draw()
    buttonAC.draw()
    # 11 - Update the window
    pygame.display.update()

    # 12 - Slow things down
    clock.tick(FPS)