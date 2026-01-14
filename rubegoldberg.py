#RuBe GoLdBeRg James, Najee and Alex

from visual import *

g=9.8 #gravity
R=.5 #radius variable

#ramp
h=10 #y distance from origin
L=10 #length variable
H=.1 #height variable
ramp=box(pos=(0,h-R,0),length=L,height=H,width=L/5,material=materials.wood)
block=box(pos=(-L/2+R,h,0),length=10*H,height=10*H,width=L/5,material=materials.wood)
block.m=100
block.p=vector(0,0,0) #because it is connected to the spring

#ball
mball=.5
x1=1 #xposition
ourball=sphere(pos=(x1,h,0),radius=R,material=materials.marble,m=mball)
ourball.p=vector(0,0,0) #initial momentum

#spring
k=2   #spring constant
x0=3  #spring contraction
spring=helix(pos=(block.pos),axis=(ourball.pos-block.pos),radius=R)

#second ball
ball2=sphere(pos=(L/2-R,h,0),radius=R,material=materials.marble)
ball2.m=mball/2 
ball2.p=vector(0,0,0)
a=vector(0,-g,0) #gravity vector

#hoop
d=10 #distance variable
dring=ball2.pos.x+d #distance of the ring
tring=sqrt(2*h/g) #kinematic equation to solve for time
ring=ring(pos=(dring,0,0),radius=R*3,axis=(0,1,0),color=color.green)

#spinning object
A=box(pos=(ring.pos.x,ring.pos.y-L/5,0),length=L/2,height=L/5,width=H,material=materials.wood)
B=box(pos=(ring.pos.x,ring.pos.y-L/5,0),length=H,height=L/5,width=L/2,material=materials.wood)
#two boxes crossed, i know, its original right?

#light
bulb=sphere(pos=(A.pos.x,A.pos.y+L/10+R,0),radius=R)
scene.lights

#view
scene.autoscale=0
scene.center=vector(dring/2,h/2,0)

#time parameters
t=0
dt=.01


click=1

while (click):
        if scene.mouse.clicked: #CLICK ACTIVATION
                click=0
                
while (spring.axis.x >= .5):
        rate(100)
        s=norm(ourball.pos-block.pos)*(mag(ourball.pos-block.pos)-x0) #distance of contraction
        F2=-k*s #hooke's law
        F1=-F2 #force on block
        block.p=block.p+dt*F1
        block.pos=block.pos+dt*(block.p/block.m)
        ourball.p=ourball.p+dt*F2
        ourball.pos=ourball.pos+dt*(ourball.p/mball)
        spring.axis=ourball.pos-block.pos
        t=t+dt
#revise the momentums for the point at which the contraction reverses
ourball.p=vector(0,0,0)
spring.p=vector(0,0,0)

while (spring.axis.x < 4.5): #this is all the opposite of the previous loop to launch the ball
        rate(100)
        s=norm(ourball.pos-block.pos)*(mag(ourball.pos-block.pos)-x0)
        F2=-k*s
        F1=-F2
        block.p=block.p+dt*F1
        block.pos=block.pos+dt*(block.p/block.m)
        ourball.p=ourball.p+dt*F2
        ourball.pos=ourball.pos+dt*(ourball.p/mball)
        spring.axis=ourball.pos-block.pos
        t=t+dt
while (ourball.pos.x < ball2.pos.x-(2*R)): #launching the ball off the spring with acceleraton
        rate(100)
        ourball.pos=ourball.pos+(ourball.p/mball)*dt

#momentum of the second ball- elastic collision assumed
ball2.p=ball2.p+ourball.p

# Compute the speed of the ring
d2=ball2.pos.x+(ball2.p.x/ball2.m)*tring
vring=-(dring-d2)/tring

while (ball2.pos.x < L/2):#modified position after collision
        rate(100)
        ball2.pos=ball2.pos+dt*(ball2.p/ball2.m)
        t=t+dt

while (ball2.pos.x <= ring.pos.x): #ball enters projectile motion
        rate(100)
        ball2.p=ball2.p+(ball2.m*a*dt) #momentum with gravity
        ball2.pos=ball2.pos+dt*(ball2.p/ball2.m)
        ring.pos.x=ring.pos.x+vring*dt #the ring will intersect with the ball according to kinematics
        t=t+dt

while (ball2.pos.x >= ring.pos.x):#continue the movement of the ball and ring
        rate(100)
        ball2.p=ball2.p+(ball2.m*a*dt)
        ball2.pos=ball2.pos+dt*(ball2.p/ball2.m)
        ring.pos.x=ring.pos.x+vring*dt
        A.rotate(angle=pi/50, axis=(0,1,0), origin=(A.pos)) #spinning object
        B.rotate(angle=pi/50, axis=(0,1,0), origin=(B.pos))
        bulb.color=color.yellow
        lamp = local_light(pos=(bulb.pos), color=color.yellow) #let there be light
        t=t+dt

        #The End




        
                        
	
	
	


