# Write code below 💖

from math import pi
from random import choice as ch

planets = [
  'Mercury',
  'Venus',
  'Earth',
  'Mars',
  'Saturn'
]
random_planet= ch(planets)

r=0
if random_planet == "Mercury":
  r = 2440
elif random_planet == "Venus":
  r = 6052
elif random_planet == "Earth":
  r = 6371
elif random_planet == "Mars":
  r = 3390
else:
  r = 58232

area = 4 * pi * r**2
area = round(area,2)
print(f'{random_planet} area is  {area}')
