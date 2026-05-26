# -*- coding: utf-8 -*-
"""
Image Processing and Matrix Manipulation Exercises

This script demonstrates:
1. Basic image loading and inspection
2. Image transformations (resize, crop, rotate, contrast)
3. Image visualization with Matplotlib
4. Matrix creation and manipulation with NumPy
5. Checkerboard and geometric pattern generation
6. Pixel intensity modifications
7. Adding borders to images

Libraries used:
- PIL (Pillow): image processing
- NumPy: numerical and matrix operations
- Matplotlib: visualization
"""

# ============================================================
# IMPORT LIBRARIES
# ============================================================

from PIL import Image, ImageEnhance
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# LOAD IMAGE
# ============================================================

# Open image
myImage = Image.open(r"C:\XXXXXX")

# Display image object information
print(myImage)


# ============================================================
# IMAGE INFORMATION
# ============================================================

# Image format (JPEG, PNG, etc.)
myImage_format = myImage.format
print(f"Image format: {myImage_format}")

# Image mode (RGB, grayscale, RGBA, etc.)
myImage_mode = myImage.mode
print(f"Image mode: {myImage_mode}")

# Image size (width, height)
myImage_size = myImage.size
print(f"Image size: {myImage_size}")

# Convert image to NumPy array
myImage_array = np.array(myImage)

# Image shape (height, width, channels)
image_shape = myImage_array.shape
print(f"Image shape: {image_shape}")

# Pixel data type
image_dtype = myImage_array.dtype
print(f"Image data type: {image_dtype}")


# ============================================================
# IMAGE DESCRIPTION
# ============================================================

if myImage_mode == 'RGB':
    description = (
        f"This is an RGB image stored in {myImage_format} format, "
        f"with dimensions {myImage_size[0]}x{myImage_size[1]} pixels "
        f"and 3 color channels (Red, Green, Blue)."
    )

elif myImage_mode == 'L':
    description = (
        f"This is a grayscale image stored in {myImage_format} format, "
        f"with dimensions {myImage_size[0]}x{myImage_size[1]} pixels "
        f"and 1 color channel."
    )

else:
    description = (
        f"This is an image in {myImage_mode} mode stored in "
        f"{myImage_format} format."
    )

print(description)


# ============================================================
# RESIZE IMAGE
# ============================================================

# Resize image to 50% of original size
new_width = int(myImage.size[0] * 0.5)
new_height = int(myImage.size[1] * 0.5)

resized_image = myImage.resize((new_width, new_height))

print("Resized image size:", resized_image.size)


# ============================================================
# DISPLAY ORIGINAL IMAGE
# ============================================================

plt.figure(figsize=(6, 6))
plt.imshow(myImage_array, cmap='gray')
plt.axis('off')
plt.title("Original Image")
plt.show()


# ============================================================
# CROP IMAGE
# ============================================================

# Convert resized image to NumPy array
resized_array = np.array(resized_image)

# Crop image using array slicing
cropped_array = resized_array[100:400, 150:400]

# Convert cropped array back to image
cropped_image = Image.fromarray(cropped_array)

# Display cropped image
plt.figure(figsize=(6, 6))
plt.imshow(cropped_image, cmap='gray')
plt.axis('off')
plt.title("Cropped Image")
plt.show()


# ============================================================
# ROTATE IMAGE
# ============================================================

# Rotate image by 90 degrees
rotated_image = cropped_image.rotate(90)


# ============================================================
# INCREASE IMAGE CONTRAST
# ============================================================

# Create contrast enhancer object
enhancer = ImageEnhance.Contrast(cropped_image)

# Increase contrast by 50%
contrasted_image = enhancer.enhance(1.5)


# ============================================================
# DISPLAY MULTIPLE IMAGE TRANSFORMATIONS
# ============================================================

fig, axes = plt.subplots(1, 4, figsize=(20, 5))

# Resized image
axes[0].imshow(resized_image, cmap='gray')
axes[0].axis('off')
axes[0].set_title('Resized Image')

# Cropped image
axes[1].imshow(cropped_image, cmap='gray')
axes[1].axis('off')
axes[1].set_title('Cropped Image')

# Rotated image
axes[2].imshow(rotated_image, cmap='gray')
axes[2].axis('off')
axes[2].set_title('Rotated Image')

# Contrast-enhanced image
axes[3].imshow(contrasted_image, cmap='gray')
axes[3].axis('off')
axes[3].set_title('Contrast Enhanced')

plt.tight_layout()
plt.show()


# ============================================================
# MATRIX CREATION
# ============================================================

# Create matrices A and B
A = np.zeros((1000, 1000))
B = np.ones((1000, 1000))

# Create matrix C (white square)
C_size = 250
C = np.ones((C_size, C_size))


# ============================================================
# CREATE CROSS PATTERN IN MATRIX A
# ============================================================

n = A.shape[0]
mid_index = n // 2

square_size = 100

# Create diagonal square patterns
for i in range(1, 9):

    # Main diagonal - lower right
    A[
        mid_index + i * square_size:
        mid_index + i * square_size + square_size,

        mid_index + i * square_size:
        mid_index + i * square_size + square_size
    ] = 1

    # Main diagonal - upper left
    A[
        mid_index - i * square_size - square_size:
        mid_index - i * square_size,

        mid_index - i * square_size - square_size:
        mid_index - i * square_size
    ] = 1

    # Anti-diagonal - lower left
    A[
        mid_index + i * square_size:
        mid_index + i * square_size + square_size,

        mid_index - i * square_size - square_size:
        mid_index - i * square_size
    ] = 1

    # Anti-diagonal - upper right
    A[
        mid_index - i * square_size - square_size:
        mid_index - i * square_size,

        mid_index + i * square_size:
        mid_index + i * square_size + square_size
    ] = 1


# ============================================================
# INSERT CENTRAL WHITE SQUARE
# ============================================================

start = mid_index - C_size // 2
end = start + C_size

# Clear center of matrix A
A[start:end, start:end] = 0

# Create final combined matrix
combined_matrix = np.zeros((1000, 1000))

# Insert cross pattern
combined_matrix[A == 1] = 1

# Insert central square
combined_matrix[start:end, start:end] = 1


# ============================================================
# DISPLAY CROSS PATTERN
# ============================================================

plt.imshow(combined_matrix, cmap='gray')
plt.axis('off')
plt.title("Cross Pattern with Central Square")
plt.show()


# ============================================================
# CREATE CHECKERBOARD PATTERN
# ============================================================

checkerboard = np.zeros((1000, 1000), dtype=int)

checkerboard[::2, ::2] = 1
checkerboard[1::2, 1::2] = 1

# Display checkerboard
plt.imshow(checkerboard, cmap='gray', interpolation='nearest')
plt.title("Checkerboard Pattern")
plt.axis('off')
plt.show()


# ============================================================
# MATRIX CONCATENATION
# ============================================================

# Fill matrix A with value 2
A = np.zeros((1000, 1000))
A += 2

B = A.copy()

# Vertical concatenation
vertical_concat = np.concatenate((B, A), axis=0)

# Horizontal concatenation
horizontal_concat = np.concatenate((B, A), axis=1)


# ============================================================
# DISPLAY CONCATENATED MATRICES
# ============================================================

plt.figure(figsize=(12, 6))

# Original matrix
plt.subplot(1, 3, 1)
plt.title("Matrix A")
plt.imshow(A, cmap='gray')
plt.axis('off')

# Vertical concatenation
plt.subplot(1, 3, 2)
plt.title("Vertical Concatenation")
plt.imshow(vertical_concat, cmap='gray')
plt.axis('off')

# Horizontal concatenation
plt.subplot(1, 3, 3)
plt.title("Horizontal Concatenation")
plt.imshow(horizontal_concat, cmap='gray')
plt.axis('off')

plt.tight_layout()
plt.show()


# ============================================================
# CREATE LARGE CHESSBOARD PATTERN
# ============================================================

A = np.zeros((1000, 1000))

square_size = 100

# Fill alternating squares
for i in range(0, A.shape[0], square_size):
    for j in range(0, A.shape[1], square_size):

        # Alternate between black and white
        if (i // square_size + j // square_size) % 2 == 0:
            A[i:i + square_size, j:j + square_size] = 1

# Display chessboard
plt.imshow(A, cmap='gray', interpolation='nearest')
plt.axis('off')
plt.title("Chessboard Pattern")
plt.show()


# ============================================================
# PIXEL INTENSITY MODIFICATION
# ============================================================

# Convert image to array
vetor = np.array(myImage)

# Increase brightness
vetor_plus = vetor + 50

# Decrease brightness
vetor_minus = vetor - 50


# ============================================================
# DISPLAY BRIGHTNESS MODIFICATIONS
# ============================================================

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# Brighter image
axes[0].imshow(vetor_plus, cmap='gray')
axes[0].axis('off')
axes[0].set_title('Image +50')

# Original image
axes[1].imshow(myImage, cmap='gray')
axes[1].axis('off')
axes[1].set_title('Original Image')

# Darker image
axes[2].imshow(vetor_minus, cmap='gray')
axes[2].axis('off')
axes[2].set_title('Image -50')

plt.tight_layout()
plt.show()


# ============================================================
# ADD 25-PIXEL BORDER TO IMAGE
# ============================================================

image_array = np.array(myImage)

# Add black borders
image_array[:25, :] = 0       # Top border
image_array[-25:, :] = 0      # Bottom border
image_array[:, :25] = 0       # Left border
image_array[:, -25:] = 0      # Right border


# ============================================================
# DISPLAY IMAGE WITH BORDER
# ============================================================

plt.imshow(image_array, cmap='gray')
plt.axis('off')
plt.title('Image with 25-Pixel Border')
plt.show()










