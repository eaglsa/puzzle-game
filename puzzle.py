import turtle
scr=turtle.Screen()
scr.setup(width=1.0, height=1.0)
scr.bgpic("images/maze.png")

t=turtle.Turtle()

t.speed(0)
t.shape("turtle")
t.shapesize(2)



#turtle default postion and dot placement
t.penup()
t.hideturtle()
t.goto(475.00,35.00)
t.dot(50,"red")
t.goto(-482.00,-29.00)


#setting heading and instruction
t.penup()
t.hideturtle()
t.goto(0,342)
t.pencolor("black")
t.write("HELP THE TURTLE REACH THE ENDPOINT",align="center",font=("arial",50,"italic"))
t.goto(-744,100)
t.write("Instruction:\n1.You may drag the\n turtle to the endpoint\n2.Do not touch the\n walls\n3.Do not cheat",align="left",font=("arial",20,"italic"))

t.goto(-482.00,-29.00)


t.showturtle()
#for traceline
t.pensize(10)
t.pencolor("green")

t.pendown()
E=t.clone()
E.penup()
E.color("yellow")
E.goto(475.00,35.00)

def move(x,y):
    t.goto(x,y)
    
#scr.onclick(move)


    if t.distance(474,34) < 10:
        # printin congrats!!
        t.pencolor("red")
        t.penup()
        t.hideturtle()
        t.goto(0,-335.00)
        t.write("CONGRATS,YOU DID IT!!!",align="center",font=("arial",20,"italic"))

        
t.ondrag(move)    
scr.mainloop()