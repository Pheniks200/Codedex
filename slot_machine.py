# Write code below 💖

import random

symbols = [ '🍒', '🍇', '🍉', '7️⃣']

def play():
    results = random.choices(symbols, k=3)

    print(' | '.join(results))

    if all(symbol == '7️⃣' for symbol in results):
      print("Jackpot! 💰")
    else: 
      print("Thanks for playing!")

    a = input("Do you want to keep playing? Y or N ").strip().upper()
    return a == "Y"
    
      
willigness = True
while willigness:
  willigness = play()



