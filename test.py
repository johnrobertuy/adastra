import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

def plot_parabola(a, b, c, x_range=(-10, 10), num_points=100):
    """
    Generates and displays a plot of a parabola.

    The parabola is defined by the quadratic equation y = ax^2 + bx + c.

    Args:
        a (float): The coefficient of the x^2 term.
        b (float): The coefficient of the x term.
        c (float): The constant term.
        x_range (tuple, optional): A tuple containing the minimum and maximum x-values for the plot.
                                  Defaults to (-10, 10).
        num_points (int, optional): The number of points to generate for the plot.
                                    Defaults to 100.
    """
    # Generate an array of x-values. [9]
    x = np.linspace(x_range[0], x_range[1], num_points)
    
    # Calculate the corresponding y-values using the quadratic equation. [2]
    y = a * x**2 + b * x + c
    
    # Create the plot.
    plt.figure(figsize=(8, 6))
    plt.plot(x, y, label=f'y = {a}x² + {b}x + {c}')
    
    # Add a title and labels. [1]
    plt.title('Parabolic Chart')
    plt.xlabel('x-axis')
    plt.ylabel('y-axis')
    
    # Add a grid for better readability. [1]
    plt.grid(True)
    
    # Add a legend to identify the curve. [1]
    plt.legend()
    
    # Display the plot.
    plt.show()

def animate_parabolic_chart(a, b, c, x_range=(-10, 10), num_points=200, interval=50):
    """
    Generates and displays an animated plot of a parabola with a moving marker.

    Args:
        a (float): The coefficient of the x^2 term.
        b (float): The coefficient of the x term.
        c (float): The constant term.
        x_range (tuple, optional): Min and max x-values. Defaults to (-10, 10).
        num_points (int, optional): Number of points (frames). Defaults to 200.
        interval (int, optional): Delay between frames in milliseconds. Defaults to 50.
    """
    # Generate data points
    x = np.linspace(x_range[0], x_range[1], num_points)
    y = a * x**2 + b * x + c

    # Set up the plot
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.plot(x, y, label=f'y = {a}x² + {b}x + {c}')
    ax.set_title('Animated Parabolic Chart')
    ax.set_xlabel('x-axis')
    ax.set_ylabel('y-axis')
    ax.grid(True)
    ax.legend()

    # Create the marker that will be animated
    marker, = ax.plot([], [], 'ro', markersize=8) # 'ro' for red circle

    # Initialization function for the animation
    def init():
        marker.set_data([], [])
        return marker,

    # Update function, called for each frame
    def update(frame):
        # set_data expects sequences, so we wrap the single coordinates in lists.
        marker.set_data([x[frame]], [y[frame]])
        return marker,

    # Create the animation
    ani = FuncAnimation(fig, update, frames=len(x),
                        init_func=init, blit=False, interval=interval)
    # The function must return the animation object.
    return ani
# --- Example Usage ---

# Example 1: A simple upward-opening parabola (y = x^2)
# plot_parabola(a=1, b=0, c=0)

# Example 2: A downward-opening parabola (y = -2x^2 + 3x + 5)
# plot_parabola(a=-2, b=3, c=5, x_range=(-5, 6))

# Example 3: A parabola shifted to the right (y = 0.5(x-4)^2 = 0.5x^2 - 4x + 8)
# plot_parabola(a=0.5, b=-4, c=8, x_range=(-2, 10))

# --- Animation Example ---
# We must store the returned animation object in a variable.
# If we don't, Python's garbage collector will discard it, and the animation won't play.
my_animation = animate_parabolic_chart(a=1, b=-2, c=-5, x_range=(-5, 7))

# Now, we show the plot.
plt.show()
