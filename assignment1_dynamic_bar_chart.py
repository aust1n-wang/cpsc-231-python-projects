# Course: CPSC 231, Fall 2026
# Assignment: Assignment 1 (Solo project)
# Description: A dynamic bar chart generator using SimpleGraphics.

from SimpleGraphics import *
#get the title
setFont("Arial", 40, "bold") 
title = input("Enter the title: ")

#get the values and colours for 3 bars
num_1 = int(input("Enter the value of bar 1: "))
num_2 = int(input("Enter the value of bar 2: "))
num_3 = int(input("Enter the value of bar 3: "))
coulor_bar_1 = (input("Enter the colour of bar 1: "))
coulor_bar_2 = (input("Enter the colour of bar 2: "))
coulor_bar_3 = input("Enter the colour of bar 3: ")

#to give the coordinate of start & end
x_coordinate = int(input ("Enter the x-coordinate of the origin: "))
y_coordinate = int(input ("Enter the y-coordinate of the origin: "))

#print the title
text(x_coordinate + 200, y_coordinate - 260,title)

#draw graph and fill colour in
#bar 1
setFill(coulor_bar_1)
polygon(x_coordinate + 30, y_coordinate, x_coordinate + 60, y_coordinate, x_coordinate + 60, y_coordinate - num_1, x_coordinate + 30, y_coordinate - num_1)

setFont("Arial",20)
text(x_coordinate + 45, y_coordinate - num_1 - 10, num_1)

#bar 2
setFill(coulor_bar_2)
polygon(x_coordinate + 90, y_coordinate, x_coordinate + 120, y_coordinate, x_coordinate + 120, y_coordinate - num_2, x_coordinate + 90, y_coordinate - num_2)

setFont("Arial",20)
text(x_coordinate + 105, y_coordinate - num_2 - 10, num_2)

#bar3
setFill(coulor_bar_3)
polygon(x_coordinate + 150, y_coordinate, x_coordinate + 180, y_coordinate, x_coordinate + 180, y_coordinate - num_3, x_coordinate + 150, y_coordinate - num_3)

setFont("Arial",20)
text(x_coordinate + 165, y_coordinate - num_3 - 10, num_3)

#draw origin point
setFill ("black")
circle(x_coordinate, y_coordinate,10)

setFont("Arial", 20, "italic")
text (x_coordinate - 10, y_coordinate + 10,"O") 


#to set the width & height of graph
chart_width = 400
chart_height = 300

#set the top & end
x_end = x_coordinate + chart_width
y_top = y_coordinate - chart_height

#draw x-axis & y-axis
line(x_coordinate, y_coordinate, x_end, y_coordinate)
line(x_coordinate, y_coordinate, x_coordinate, y_top)

#draw arrows for x-axis & y-axis
polygon(x_end, y_coordinate, x_end - 10, y_coordinate - 5, x_end - 10, y_coordinate + 5)
polygon(x_coordinate, y_top - 5, x_coordinate + 5, y_top, x_coordinate - 5, y_top)

#draw x & y around the end of x & y axis
setFont("Arial",30)
text(x_end + 20, y_coordinate, "X")

setFont("Arial",30)
text(x_coordinate + 20, y_top + 10, "Y")
