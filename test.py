import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation


def plot_sine(amplitude=1.0, frequency=1.0, phase=0.0, x_range=(-10, 10), num_points=100):
    """
    Generates and displays a plot of a sine curve.

    The sine curve is defined by y = amplitude * sin(2*pi*frequency*x + phase).

    Args:
        amplitude (float): Peak amplitude of the sine wave.
        frequency (float): Frequency in cycles per unit of x.
        phase (float): Phase shift in radians.
        x_range (tuple, optional): (min_x, max_x). Defaults to (-10, 10).
        num_points (int, optional): Number of points to generate. Defaults to 100.
    """
    x = np.linspace(x_range[0], x_range[1], num_points)
    y = amplitude * np.sin(2 * np.pi * frequency * x + phase)

    plt.figure(figsize=(8, 6))
    plt.plot(x, y, label=f'y = {amplitude}·sin(2π·{frequency}x + {phase})')
    plt.title('Sine Curve')
    plt.xlabel('x-axis')
    plt.ylabel('y-axis')
    plt.grid(True)
    plt.legend()
    plt.show()


def animate_sine_chart(amplitude=1.0, frequency=1.0, phase=0.0, x_range=(-10, 10), num_points=200, interval=50):
    """
    Creates an animated sine curve with a moving marker.

    Args:
        amplitude (float): Peak amplitude of the sine wave.
        frequency (float): Frequency in cycles per unit of x.
        phase (float): Phase shift in radians.
        x_range (tuple, optional): (min_x, max_x). Defaults to (-10, 10).
        num_points (int, optional): Frames / points. Defaults to 200.
        interval (int, optional): Delay between frames in milliseconds. Defaults to 50.

    Returns:
        matplotlib.animation.FuncAnimation: The animation object.
    """
    x = np.linspace(x_range[0], x_range[1], num_points)
    y = amplitude * np.sin(2 * np.pi * frequency * x + phase)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.plot(x, y, label=f'y = {amplitude}·sin(2π·{frequency}x + {phase})')
    ax.set_title('Animated Sine Curve')
    ax.set_xlabel('x-axis')
    ax.set_ylabel('y-axis')
    ax.grid(True)
    ax.legend()

    marker, = ax.plot([], [], 'ro', markersize=6)

    def init():
        marker.set_data([], [])
        return marker,

    def update(frame):
        marker.set_data([x[frame]], [y[frame]])
        return marker,

    ani = FuncAnimation(fig, update, frames=len(x), init_func=init, blit=False, interval=interval)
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
# Example usage: plot or animate a sine curve
# Uncomment one of the lines below to run.

# Simple static sine plot
# plot_sine(amplitude=1.0, frequency=0.5, phase=0.0, x_range=(-5, 7))

# Animated sine curve
my_animation = animate_sine_chart(amplitude=1.0, frequency=0.25, phase=0.0, x_range=(-5, 7))
plt.show()
