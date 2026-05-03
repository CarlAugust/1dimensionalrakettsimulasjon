# m * a = F - L - G = dm * drivstoffenergi * dt - l * v**v - m*g
import numpy as np
import matplotlib.pyplot as plt
import math

escape_velocity = 11200

def Luftkoeffisient(h):
    if (h > 100000):
        return 0
    H = 8500
    p0 = 1.225  

    p = p0 * math.exp(-h / H) # Magisk formell jeg fikk fra KI for lufttetthet

    # 0.3 er en tilfeldig verdi jeg valgte basert på annen kode jeg har sett
    return 0.3 * p

def Luftmotstand(v, k):
    return k * v * (abs(v))

def Gravitasjonskraft(m, g):
    return m * g

# https://en.wikipedia.org/wiki/Gravity_of_Earth
def Gravitasjonskonstant(h):
    Re = 6371.0 * 1000
    g0 = 9.81
    return g0*(((Re)/(Re + h))**2)

def FireTheRocket(drivstoff):  
    t_array = []
    y_array = []
    a_array = []
    v_array = []

    dt = 0.05 # Tidssteg
    t = 0
    y = 1 # posisjon
    a = 0 # Akselerasjon
    v = 0 # Fart
    top_v = 0
    m_uten_drivstoff = 1500
    m = drivstoff + m_uten_drivstoff

    drivstoff_kraft = 5000
    drivstoff_bruk = ((Gravitasjonskraft(m, 9.81)) / drivstoff_kraft) * 1.5 # Hvor mange kg / s drivstoff burde skipet bruke
 
    while (y > 0 and t < 1000): 

        FThrust = 0
        delta_m = 0        
        if (m >= m_uten_drivstoff):
            FThrust = drivstoff_bruk * drivstoff_kraft
            delta_m = drivstoff_bruk * dt
        
        
        g = Gravitasjonskonstant(y)
        G = Gravitasjonskraft(m, g)

        k = Luftkoeffisient(y)
        L = Luftmotstand(v, k)
        
        a = (FThrust - G - L) / m

        m -= delta_m
        v += a * dt
        y += v * dt
        t += dt
            
        top_v = max(top_v, v)  
        v_array.append(v)
        t_array.append(t)
        y_array.append(y)
        a_array.append(a)


    return top_v, t_array, y_array, v_array, a_array

drivstoff = 5
t_array = []
y_array = []
v_array = []
a_array = []

topv_array = []
drivstoff_array = []

while True:
    print(f"Simulerer en rakett med {drivstoff}kg drivstoff!")
    result, t_array, y_array, v_array, a_array = FireTheRocket(drivstoff) 
    topv_array.append(result)
    drivstoff_array.append(drivstoff)

    if result > escape_velocity:
        break
    else:        
        drivstoff = drivstoff * 2
        
  
fig, axes = plt.subplots(1, 4, figsize=(13, 4))

axes[0].plot(t_array, y_array, color='orange', linewidth=2, label='posisjon')
axes[0].set_xlabel("Tid (sekund)")
axes[0].set_ylabel("Høyde (m)")
axes[0].grid(True, linestyle='--')
axes[0].legend()

axes[1].plot(t_array, a_array, color='blue', linewidth=2, label='akselerasjon')
axes[1].set_xlabel("Tid (sekund)")
axes[1].set_ylabel("a (m/s**2)")
axes[1].grid(True, linestyle='--')
axes[1].legend()
    
axes[2].plot(t_array, v_array, color='red', linewidth=2, label='fart')
axes[2].set_xlabel("Tid (sekund)")
axes[2].set_ylabel("Fart (m/s)")
axes[2].grid(True, linestyle='--')
axes[2].legend()

axes[3].plot(drivstoff_array, topv_array, color='red', linewidth=2, label='Toppfart')
axes[3].set_xlabel("Drivstoff (kg)")
axes[3].set_ylabel("Toppfart (m/s)")
axes[3].grid(True, linestyle='--')
axes[3].legend()

plt.suptitle("Rakett simulasjon", fontsize=15)
plt.tight_layout()
plt.savefig("graf.png", dpi=150)    
plt.show()


    
