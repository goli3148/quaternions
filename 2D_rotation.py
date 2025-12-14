import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 2D point rotation function
def rotation(angle_theta, point):
    angle_theta = np.deg2rad(angle_theta)
    rotation_matrix = np.array([
        [np.cos(angle_theta), -np.sin(angle_theta)],
        [np.sin(angle_theta), np.cos(angle_theta)]
    ])
    return rotation_matrix @ point

# Initialize plot
fig, ax = plt.subplots()
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_aspect('equal')

# Original point (x, y)
x = 5
y = 6
point = np.array([[x], [y]])

# Plot the original point
line, = ax.plot([], [], 'ro')  # 'ro' for red circle
origin_line, = ax.plot([], [], 'bo')  # 'bo' for blue circle at origin

# Function to update the plot in each frame
def update(frame):
    # Clear previous point
    line.set_data([], [])
    
    # Rotate the point
    rotated_point = rotation(frame, point)
    
    # Update the data of the point
    line.set_data(rotated_point[0], rotated_point[1])
    
    # Show the origin as a reference (must be iterable)
    origin_line.set_data([0], [0])  # Origin at (0, 0)

    return line, origin_line

# Create the animation
ani = animation.FuncAnimation(fig, update, frames=np.arange(0, 360, 1), interval=50)

# Show the plot with animation
plt.show()
