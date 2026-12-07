from turtle import *
from colorsys import *
import recorder

bgcolor("black")
tracer(20)
pensize(2)
recorder.start("rainbow_whirlpool", every=3)

hue = 0.6
goto(-140, 170)

for i in range(250):
    shade = hsv_to_rgb(hue, 1, 1)
    fillcolor(shade)
    begin_fill()
    left(121)
    circle(25, 180)
    circle(-25, 180)
    circle(20)
    backward(350 - i)
    hue += 0.004
    end_fill()

recorder.stop()
done()
