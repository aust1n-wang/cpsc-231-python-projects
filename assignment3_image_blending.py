# Course: CPSC 231, Fall 2026
# Assignment: Assignment 3 (Pair project)
# Description: An image manipulation program using SimpleGraphics.

from SimpleGraphics import *

# Menu options and strip size
OPTION_ALL = 1
OPTION_HORIZONTAL = 2
OPTION_VERTICAL = 3
STRIP_SIZE = 100
HALF_STRIP = STRIP_SIZE // 2

MENU = ("\t1 - combine two whole images\n"
        "\t2 - blend horizontally\n"
        "\t3 - blend vertically")


## Handle user input for the image names and the combination option
# @param: no parameters
# @return: the name of the first image, the name of the second image,
#          and the user's combination choice
def handleInput():
    # Get the image file names
    img1_name = input("Enter the name of the first image: ")
    img2_name = input("Enter the name of the second image: ")

    # Get the combination choice
    print("Choose one of the following options:")
    print(MENU)
    choice = int(input(">> "))

    # Ask again until the choice is between 1 and 3
    while choice < OPTION_ALL or choice > OPTION_VERTICAL:
        print("Please enter 1, 2, or 3:")
        print(MENU)
        choice = int(input(">> "))

    return img1_name, img2_name, choice


## Blend two pixels from two images into a single pixel
# @param img1: original image 1
# @param img2: original image 2
# @param x: the x coordinate of the pixels
# @param y: the y coordinate of the pixels
# @return: the red, green, and blue values of the resulting pixel
def blendPixel(img1, img2, x, y):
    r1, g1, b1 = getPixel(img1, x, y)
    r2, g2, b2 = getPixel(img2, x, y)

    # Average each color component
    avg_r = (r1 + r2) // 2
    avg_g = (g1 + g2) // 2
    avg_b = (b1 + b2) // 2

    return avg_r, avg_g, avg_b


## Combine two whole images
# @param img1: original image 1
# @param img2: original image 2
# @return: the image that results from combining the two images entirely
def combineAll(img1, img2):
    width = getWidth(img1)
    height = getHeight(img1)
    combined_img = createImage(width, height)

    # Blend every pixel
    for x in range(width):
        for y in range(height):
            r, g, b = blendPixel(img1, img2, x, y)
            putPixel(combined_img, x, y, r, g, b)

    return combined_img


## Combine parts of two images horizontally or vertically
# @param img1: original image 1
# @param img2: original image 2
# @param option: the option the user picked (horizontal or vertical)
# @return: the resulting partially combined image
def combineParts(img1, img2, option):
    width = getWidth(img1)
    height = getHeight(img1)
    combined_img = createImage(width, height)

    # Find where the blended strip starts and ends
    if option == OPTION_HORIZONTAL:
        start = height // 2 - HALF_STRIP
    else:
        start = width // 2 - HALF_STRIP
    end = start + STRIP_SIZE

    # Use image 1 before the strip, a blend in the strip, image 2 after it
    for x in range(width):
        for y in range(height):
            if option == OPTION_HORIZONTAL:
                position = y
            else:
                position = x

            if position < start:
                r, g, b = getPixel(img1, x, y)
            elif position < end:
                r, g, b = blendPixel(img1, img2, x, y)
            else:
                r, g, b = getPixel(img2, x, y)

            putPixel(combined_img, x, y, r, g, b)

    return combined_img


## Run the program: get input, load the images, combine them, and draw the result
# @param: no parameters
# @return: no return value
def main():
    file1, file2, option = handleInput()
    img1 = loadImage(file1)
    img2 = loadImage(file2)

    # Make the window the same size as the original images
    resize(getWidth(img1), getHeight(img1))

    if option == OPTION_ALL:
        result_img = combineAll(img1, img2)
    else:
        result_img = combineParts(img1, img2, option)

    drawImage(result_img, 0, 0)


main()
