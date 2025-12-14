import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

class Rotation:
    def __init__(self, theta: float = 0.0, phi: float = 0.0, psi: float = 0.0):
        self.theta = theta  # Rotation around Z-axis
        self.phi = phi      # Rotation around X-axis
        self.psi = psi      # Rotation around Y-axis
    
    def z(self):
        """Rotation matrix for Z-axis rotation (around theta)"""
        return np.array([
            [np.cos(self.theta), -np.sin(self.theta), 0],
            [np.sin(self.theta),  np.cos(self.theta), 0],
            [0,                  0,                   1]
        ])
    
    def x(self):
        """Rotation matrix for X-axis rotation (around phi)"""
        return np.array([
            [1,                0,                 0],
            [0, np.cos(self.phi), -np.sin(self.phi)],
            [0, np.sin(self.phi),  np.cos(self.phi)]
        ])
    
    def y(self):
        """Rotation matrix for Y-axis rotation (around psi)"""
        return np.array([
            [ np.cos(self.psi), 0, np.sin(self.psi)],
            [0,                 1,                0],
            [-np.sin(self.psi), 0, np.cos(self.psi)]
        ])
    
    def rotate_point(self, point: np.ndarray, order: str = 'xyz'):
        """Rotate a point in 3D space by applying rotations in the specified order"""
        # Determine the order of rotations
        if order == 'xyz':
            rotation_mat = self.x() @ self.y() @ self.z()
        elif order == 'xzy':
            rotation_mat = self.x() @ self.z() @ self.y()
        elif order == 'yzx':
            rotation_mat = self.y() @ self.z() @ self.x()
        elif order == 'yxz':
            rotation_mat = self.y() @ self.x() @ self.z()
        elif order == 'zyx':
            rotation_mat = self.z() @ self.y() @ self.x()
        elif order == 'zyx':
            rotation_mat = self.z() @ self.x() @ self.y()
        else:
            raise ValueError("Invalid rotation order. Choose one of ['xyz', 'xzy', 'yzx', 'yxz', 'zyx']")
        
        # Apply the rotation to the point
        return rotation_mat @ point

# Create a figure and axis for the plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Set up plot limits
ax.set_xlim([-2, 2])
ax.set_ylim([-2, 2])
ax.set_zlim([-2, 2])

# Initialize the point to rotate
point = np.array([[1], [1], [1]])  # Example point to rotate

# Rotation object with arbitrary angles (in radians)
rotation = Rotation(theta=np.radians(30), phi=np.radians(45), psi=np.radians(180))

# Create a scatter plot to show the point
scat, = ax.plot([point[0][0]], [point[1][0]], [point[2][0]], 'ro')

# Rotation orders to animate
rotation_orders = ['xyz', 'xzy', 'yzx', 'yxz', 'zyx']

# Function to update the plot in each frame
def update(frame):
    # Get the current rotation order
    order = rotation_orders[frame % len(rotation_orders)]
    
    # Rotate the point with the selected order
    rotated_point = rotation.rotate_point(point, order=order)
    
    # Update the point's position in the plot
    # scat._offsets3d = ([rotated_point[0]], [rotated_point[1]], [rotated_point[2]])
    ax.plot([rotated_point[0][0]], [rotated_point[1][0]], [rotated_point[2][0]], 'bo')
    
    # Set the title to show the current order
    ax.set_title(f"Rotation order: {order}")
    
    return scat,

# Create the animation
ani = animation.FuncAnimation(fig, update, frames=len(rotation_orders), interval=1000, repeat=True)

# Show the animation
plt.show()
