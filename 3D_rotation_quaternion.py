import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Functions for quaternion operations
def quaternion_multiply(q1, q2):
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    w = w1*w2 - x1*x2 - y1*y2 - z1*z2
    x = w1*x2 + x1*w2 + y1*z2 - z1*y2
    y = w1*y2 - x1*z2 + y1*w2 + z1*x2
    z = w1*z2 + x1*y2 - y1*x2 + z1*w2
    return np.array([w, x, y, z])

def quaternion_conjugate(q):
    w, x, y, z = q
    return np.array([w, -x, -y, -z])

def rotate_vector_with_quaternion(v, q_R):
    q_A = np.array([0, v[0], v[1], v[2]])  # Convert vector to pure quaternion
    q_R_conj = quaternion_conjugate(q_R)    # Conjugate of rotation quaternion
    q_temp = quaternion_multiply(q_R, q_A)  # Perform rotation q_R * q_A
    q_B = quaternion_multiply(q_temp, q_R_conj)  # Perform rotation q_R * q_A * q_R_conj
    return q_B[1:]  # Extract rotated vector (x, y, z)

# Initialize plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Set up plot limits
ax.set_xlim([-1, 1])
ax.set_ylim([-1, 1])
ax.set_zlim([-1, 1])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

# Initial point and rotation quaternion
point = np.array([1, 1, 0])  # Starting point (on x-axis)
q_R = np.array([np.cos(np.pi/4), np.sin(np.pi/4), np.sin(np.pi/4), np.sin(np.pi/4)])  # Quaternion for 90 degree rotation around x-axis

# Plot the initial point
point_marker, = ax.plot([], [], [], 'ro')

# Create a line for the rotation path
path_line, = ax.plot([], [], [], 'g--', label="Path")

# Rotation function for the animation
def update(frame):
    global q_R
    # Apply quaternion rotation
    rotated_point = rotate_vector_with_quaternion(point, q_R)
    
    # Update point position
    point_marker.set_data([rotated_point[0]], [rotated_point[1]])  # Corrected to sequence
    point_marker.set_3d_properties([rotated_point[2]])  # 3D properties for z
    
    # Update rotation path
    path_line.set_data([0, rotated_point[0]], [0, rotated_point[1]])
    path_line.set_3d_properties([0, rotated_point[2]])
    
    # Optionally, rotate the quaternion for the next frame (simulate continuous rotation)
    angle = frame * np.pi / 50  # Rotate by a small angle for each frame
    q_R = np.array([np.cos(angle/2), np.sin(angle/2), 0, 0])  # Rotation quaternion
    
    return point_marker, path_line

# Create animation
ani = FuncAnimation(fig, update, frames=100, interval=50, blit=True)

plt.show()
