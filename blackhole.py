import math

# Constants
G = 6.67430e-11       # Gravitational constant (m^3 kg^-1 s^-2)
c = 299792458         # Speed of light (m/s)
M_sun = 1.989e30      # Solar mass (kg)

def black_hole_speed(mass_in_solar_masses):
    # Convert mass to kg
    M = mass_in_solar_masses * M_sun
    
    # Schwarzschild radius
    Rs = 2 * G * M / c**2
    
    # ISCO radius for Schwarzschild black hole
    r_isco = 3 * Rs
    
    # Orbital velocity at ISCO
    v = math.sqrt(G * M / r_isco)
    
    return Rs, v

# Example: 10 solar mass black hole
Rs, v = black_hole_speed(10)
print(f"Schwarzschild radius: {Rs:.2f} meters")
print(f"Orbital speed at ISCO: {v/c:.3f} c")
