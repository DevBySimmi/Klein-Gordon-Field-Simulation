import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft2, ifft2

# Parameters
N = 64
L = 10.0
dt = 0.01
m = 1.0

# Grid
x = np.linspace(-L/2, L/2, N, endpoint=False)
X, Y = np.meshgrid(x, x)

kx = 2 * np.pi * np.fft.fftfreq(N, L/N)
kx, ky = np.meshgrid(kx, kx)

# Initial Gaussian Pulse
phi = np.exp(-(X**2 + Y**2)/2)
pi = np.zeros((N, N))

# Dispersion relation
omega = np.sqrt(kx**2 + ky**2 + m**2)

def evolve(phi, pi, t):
    phi_k = fft2(phi)
    pi_k = fft2(pi)

    phi_k_new = (
        phi_k*np.cos(omega*t)
        + pi_k*np.sin(omega*t)/omega
    )

    pi_k_new = (
        -phi_k*omega*np.sin(omega*t)
        + pi_k*omega*np.cos(omega*t)
    )

    return (
        ifft2(phi_k_new).real,
        ifft2(pi_k_new).real
    )

plt.style.use('dark_background')

for i in range(20):

    phi, pi = evolve(phi, pi, dt*10)

    plt.clf()

    # Heatmap
    im = plt.imshow(
        phi,
        extent=[-L/2, L/2, -L/2, L/2],
        origin='lower',
        cmap='plasma'
    )

    # Contours
    contours = plt.contour(
        X, Y, phi,
        colors='white',
        linewidths=0.8,
        levels=10
    )

    plt.clabel(contours, inline=True, fontsize=8)

    # Gradient vectors
    gy, gx = np.gradient(phi)

    plt.quiver(
        X[::4, ::4],
        Y[::4, ::4],
        gx[::4, ::4],
        gy[::4, ::4],
        color='cyan',
        scale=25
    )

    # Center marker
    plt.scatter(
        0, 0,
        color='red',
        s=100,
        marker='+'
    )

    plt.title(
        f'Klein-Gordon Scalar Field | t={i*0.1:.2f}'
    )

    plt.xlabel('x')
    plt.ylabel('y')

    plt.colorbar(im, label='φ')

    plt.pause(0.1)

plt.show()