import random

while True:
    
    stp = input('Wähle: Schere, Stein oder Papier:\n ').lower()

    
    computer = random.choice(['schere', 'stein', 'papier'])

    
    print('Computer wählt:', computer.capitalize())

  
    if stp == computer:
        print('Unentschieden')


    elif (stp == 'schere' and computer == 'papier') or \
         (stp == 'papier' and computer == 'stein') or \
         (stp == 'stein' and computer == 'schere'):
        print('Gut gespielt, du hast gewonnen!')

    
    else:
        print('Du hast verloren.')

    
    beenden = input('Willst du noch eine Runde? ja/nein:\n').lower()
    if beenden != 'ja':
        print("Danke fürs Spielen! Auf Wiedersehen!")
        break









      
