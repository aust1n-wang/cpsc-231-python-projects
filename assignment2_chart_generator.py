# Course: CPSC 231, Fall 2026
# Assignment: Assignment 2 (Pair project)
# Description: A menu-driven chart generator (pie chart and bar chart) using SimpleGraphics.

from SimpleGraphics import *
import random

# layout values (the default window is 800 x 600)
# position of the chart title (shared by both charts)
centre_x = 400
title_y = 40

# position and size of the pie chart (adjusted pie_y for better vertical centering)
pie_x = 200
pie_y = 120
pie_diameter = 400

# position, spacing and box size of the pie chart legend
legend_x = 20
legend_y_start = 20
legend_spacing = 25
legend_box_size = 10
legend_text_offset_x = 20   # gap between the colour box and its label
legend_text_offset_y = 5    # centres the label vertically on the colour box

# position and size of the bar chart
chart_left = 100
chart_right = 700
chart_top = 100
chart_bottom = 500
max_bar_value = 400
bar_width = 60
value_label_offset = 10     # gap between the top of a bar and its value
bar_label_offset = 15       # gap between the x axis and the bar label

# flag that keeps the menu loop running until the user chooses Exit
is_running = True

# main menu loop
while is_running:
    # display the menu and get the user's choice
    print("Chart Creation Menu")
    print("1. Pie Chart")
    print("2. Bar Chart")
    print("3. Exit")

    choice = int(input("Select your chart type >> "))
    # option 1: pie chart
    if choice == 1:
        # use clear() to remove the old chart, then get the pie chart input
        clear()
        print("\n--- You chose Pie Chart ---")
        pie_title = input("Enter the title of the chart: ")
        num_sectors = int(input("Enter the number of sectors (2 to 6): "))
        total_value = float(input("Enter the total value of all sectors: "))

        # lists to store the label and value of every sector
        sector_labels = []
        sector_values = []

        # ask for every sector except the last one
        for i in range(num_sectors - 1):
            label = input(f"Label sector {i + 1}: ")
            value = float(input(f"Enter the value of the {label} sector: "))
            sector_labels.append(label)
            sector_values.append(value)

        # the last sector gets whatever value is left (total - sum of the others)
        last_label = input(f"Label sector {num_sectors}: ")
        sector_labels.append(last_label)
        sector_values.append(total_value - sum(sector_values))
        print("")

        # draw the title
        setFont("Arial", 24)
        text(centre_x, title_y, pie_title)

        # use a smaller font for the legend labels
        setFont("Arial", 12)

        # the first sector starts at angle 0, every next sector starts where the last one ended
        current_angle = 0

        # draw each sector and its legend entry
        for i in range(num_sectors):
            # the angle of a sector is its share of the total value out of 360 degrees
            angle_extent = sector_values[i] / total_value * 360

            # pick a random colour for this sector and use it as the fill colour
            red = random.randrange(0, 256)
            green = random.randrange(0, 256)
            blue = random.randrange(0, 256)
            setFill(red, green, blue)

            # use pieSlice() to draw the sector, then move the start angle forward
            pieSlice(pie_x, pie_y, pie_diameter, pie_diameter,
                     current_angle, angle_extent)
            current_angle = current_angle + angle_extent

            # draw the legend: a small box in the sector colour with its label beside it
            legend_y = legend_y_start + legend_spacing * i
            rect(legend_x, legend_y, legend_box_size, legend_box_size)
            text(legend_x + legend_text_offset_x,
                 legend_y + legend_text_offset_y,
                 sector_labels[i], "w")

        print("Your chart is completed.")

    # option 2: bar chart
    elif choice == 2:
        # use clear() to remove the old chart, then get the bar chart input
        clear()
        print("\n--- You chose Bar Chart ---")
        bar_title = input("Enter the title of the chart: ")
        num_bars = int(input("Enter the number of bars (2 to 6): "))
        grid_interval = int(input("Enter the gridline interval (10 to 100): "))
        y_label = input("Enter the label for the Y-Axis: ")

        # lists to store the label and value of every bar
        bar_labels = []
        bar_values = []
        for i in range(num_bars):
            label = input(f"Label bar {i + 1}: ")
            value = int(input(f"Enter the value of bar {label}: "))
            bar_labels.append(label)
            bar_values.append(value)

        # draw the title, then the y axis label to the left of the y axis
        setFont("Arial", 24)
        text(centre_x, title_y, bar_title)
        setFont("Arial", 14)
        text(chart_left - 10, (chart_top + chart_bottom) / 2, y_label, "e")

        # Draw x-axis and y-axis FIRST so they don't cover the bottom of the bars
        setArrow(tk.LAST)
        line(chart_left, chart_bottom, chart_right, chart_bottom)
        setArrow(tk.LAST)
        line(chart_left, chart_bottom, chart_left, chart_top)

        # draw the horizontal gridlines with their values on the right (starting from 0 to include baseline)
        setFont("Arial", 10)
        for grid_value in range(0, max_bar_value + 1, grid_interval):
            grid_y = chart_bottom - grid_value
            line(chart_left, grid_y, chart_right, grid_y)
            text(chart_right + 10, grid_y, grid_value, "w")

        # each bar gets an equal slot, and the bar is centred inside its slot
        slot_width = (chart_right - chart_left) / num_bars

        # draw the bars with the value above and the label below
        for i in range(num_bars):
            bar_centre = chart_left + slot_width * (i + 0.5)

            # bar_top = chart_bottom - value so the bar sits above the x axis
            bar_top = chart_bottom - bar_values[i]

            # pick a random colour for this bar and use it as the fill colour
            red = random.randrange(0, 256)
            green = random.randrange(0, 256)
            blue = random.randrange(0, 256)
            setFill(red, green, blue)

            # use rect() to draw the bar, then text() for its value and label
            rect(bar_centre - bar_width / 2, bar_top, bar_width, bar_values[i])
            text(bar_centre, bar_top - value_label_offset, bar_values[i])
            text(bar_centre, chart_bottom + bar_label_offset, bar_labels[i])

        print("Your chart is completed.")

    # option 3: exit
    elif choice == 3:
        print("Exiting program. Goodbye!")
        is_running = False

    # any other number is not a valid menu option
    else:
        print("Invalid choice, please select 1, 2, or 3.")
