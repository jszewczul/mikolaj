import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Tworzenie wykresu i osi
fig, ax = plt.subplots(figsize=(8, 10))

# Tło (zimowe niebo)
ax.set_facecolor('#1a2a6c')
fig.patch.set_facecolor('#1a2a6c')

# 1. Brzuch/Ciało (Czerwone koło)
body = patches.Circle((0, -2), radius=3, color='#c0392b', zorder=1)
ax.add_patch(body)

# Pas (Czarny prostokąt)
belt = patches.Rectangle((-2.6, -2.3), 5.2, 0.6, color='black', zorder=2)
ax.add_patch(belt)

# Klamra pasa (Złoty kwadrat)
buckle_outer = patches.Rectangle((-0.5, -2.4), 1.0, 0.8, color='#f1c40f', zorder=3)
buckle_inner = patches.Rectangle((-0.25, -2.25), 0.5, 0.5, color='black', zorder=4)
ax.add_patch(buckle_outer)
ax.add_patch(buckle_inner)

# Główne guziki
button1 = patches.Circle((0, -0.5), radius=0.15, color='black', zorder=2)
button2 = patches.Circle((0, -1.2), radius=0.15, color='black', zorder=2)
ax.add_patch(button1)
ax.add_patch(button2)

# 2. Buty (Czarne elipsy)
boot_left = patches.Ellipse((-1.2, -4.8), width=1.2, height=0.6, color='#2c3e50', zorder=1)
boot_right = patches.Ellipse((1.2, -4.8), width=1.2, height=0.6, color='#2c3e50', zorder=1)
ax.add_patch(boot_left)
ax.add_patch(boot_right)

# 3. Twarz (Cieliste koło)
face = patches.Circle((0, 1.5), radius=1.2, color='#fedfcd', zorder=2)
ax.add_patch(face)

# Oczy (Czarne kropki)
eye_left = patches.Circle((-0.4, 1.7), radius=0.1, color='black', zorder=5)
eye_right = patches.Circle((0.4, 1.7), radius=0.1, color='black', zorder=5)
ax.add_patch(eye_left)
ax.add_patch(eye_right)

# Nos (Czerwony/Różowy nosek)
nose = patches.Circle((0, 1.4), radius=0.15, color='#e74c3c', zorder=5)
ax.add_patch(nose)

# Rumieńce
blush_left = patches.Circle((-0.7, 1.3), radius=0.18, color='#ff7675', alpha=0.6, zorder=4)
blush_right = patches.Circle((0.7, 1.3), radius=0.18, color='#ff7675', alpha=0.6, zorder=4)
ax.add_patch(blush_left)
ax.add_patch(blush_right)

# 4. Broda (Duże białe koła nakładające się na siebie)
beard_center = patches.Circle((0, 0.6), radius=1.1, color='white', zorder=3)
beard_l = patches.Circle((-0.6, 0.8), radius=0.8, color='white', zorder=3)
beard_r = patches.Circle((0.6, 0.8), radius=0.8, color='white', zorder=3)
ax.add_patch(beard_center)
ax.add_patch(beard_l)
ax.add_patch(beard_r)

# Wąsy
moustache_l = patches.Ellipse((-0.3, 1.15), width=0.8, height=0.3, angle=-10, color='#f5f6fa', zorder=5)
moustache_r = patches.Ellipse((0.3, 1.15), width=0.8, height=0.3, angle=10, color='#f5f6fa', zorder=5)
ax.add_patch(moustache_l)
ax.add_patch(moustache_r)

# 5. Czapka (Czerwony trójkąt i białe futerko)
hat_trim = patches.Ellipse((0, 2.5), width=2.4, height=0.5, color='white', zorder=4)
ax.add_patch(hat_trim)

# Trójkąt czapki
hat = patches.Polygon([[-1.1, 2.5], [1.1, 2.5], [0, 4.3]], color='#c0392b', zorder=3)
ax.add_patch(hat)

# Pompon
pompon = patches.Circle((0, 4.4), radius=0.25, color='white', zorder=4)
ax.add_patch(pompon)

# Ręce (Czerwone elipsy i białe rękawiczki)
arm_left = patches.Ellipse((-2.5, -1.0), width=1.2, height=0.6, angle=30, color='#c0392b', zorder=2)
arm_right = patches.Ellipse((2.5, -1.0), width=1.2, height=0.6, angle=-30, color='#c0392b', zorder=2)
glove_left = patches.Circle((-2.9, -0.7), radius=0.3, color='white', zorder=3)
glove_right = patches.Circle((2.9, -0.7), radius=0.3, color='white', zorder=3)
ax.add_patch(arm_left)
ax.add_patch(arm_right)
ax.add_patch(glove_left)
ax.add_patch(glove_right)

# Dodatkowy śnieg w tle dla klimatu
snow1 = patches.Circle((-3, 3), radius=0.08, color='white', alpha=0.8)
snow2 = patches.Circle((3, 2), radius=0.06, color='white', alpha=0.8)
snow3 = patches.Circle((-2.5, -3), radius=0.07, color='white', alpha=0.8)
snow4 = patches.Circle((2.8, -4), radius=0.05, color='white', alpha=0.8)
snow5 = patches.Circle((1, 4), radius=0.07, color='white', alpha=0.8)
for s in [snow1, snow2, snow3, snow4, snow5]:
    ax.add_patch(s)

# Konfiguracja wykresu
ax.set_xlim(-5, 5)
ax.set_ylim(-6, 6)
ax.set_aspect('equal')
plt.axis('off')
plt.title("Wesolych Swiat! (Santa Claus)", fontsize=20, color='white', pad=20, weight='bold')

# Wyświetlenie rysunku
plt.show()
