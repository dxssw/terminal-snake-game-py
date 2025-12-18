import random, os, time, winsound
matriz = [[' ' for i in range(20)] for i in range(20)]
from pynput.keyboard import Listener

a = 10
b = 10
c = 10
d = 11
e = 10
f = 12
cobrinhainicial =[
    [b, a],
    [d, c],
    [f, e]
    ]

def moveUp():
    posicaoantiga = []
    for parte in range(len(cobrinhainicial)):
        posicaoantiga.append(cobrinhainicial[parte][0 : 2])
    cobrinhainicial[0][0] -= 1
    for i in range(len(posicaoantiga ) - 1):
     cobrinhainicial[i + 1] = posicaoantiga[i]

def moveDown():
    posicaoantiga = []
    for parte in range(len(cobrinhainicial)):
        posicaoantiga.append(cobrinhainicial[parte][0 : 2])
    cobrinhainicial[0][0] += 1
    for i in range(len(posicaoantiga ) - 1):
     cobrinhainicial[i + 1] = posicaoantiga[i]


def moveLeft():
    posicaoantiga = []
    for parte in range(len(cobrinhainicial)):
        posicaoantiga.append(cobrinhainicial[parte][0 : 2])
    cobrinhainicial[0][1] -= 1
    for i in range(len(posicaoantiga ) - 1):
     cobrinhainicial[i + 1] = posicaoantiga[i]


def moveRight():
    posicaoantiga = []
    for parte in range(len(cobrinhainicial)):
        posicaoantiga.append(cobrinhainicial[parte][0 : 2])
    cobrinhainicial[0][1] += 1
    for i in range(len(posicaoantiga ) - 1):
     cobrinhainicial[i + 1] = posicaoantiga[i]



maçã1 = random.randint(0, 19)
maçã2 = random.randint(0, 19)
maçã = [maçã1, maçã2]
while maçã in cobrinhainicial:
   maçã1 = random.randint(0, 19)
   maçã2 = random.randint(0, 19)
   maçã = [maçã1, maçã2]

teclas = []
def pressionado(key):
   if key.char.isalpha():
     if key.char == 'w':
         teclas.append('up')
     elif key.char == 'a':
         teclas.append('left')
     elif key.char == 's':
         teclas.append('down')
     elif key.char == 'd':
         teclas.append('right')


listener = Listener(on_press=pressionado)
listener.start()


while True:
   if len(teclas) > 0:
     lastinput = teclas[len(teclas) -1]
     if lastinput == 'up':
        moveUp()
     elif lastinput == 'left':
        moveLeft()
     elif lastinput == 'down':
        moveDown()
     elif lastinput == 'right':
        moveRight()
   if cobrinhainicial[0] == maçã:
      while maçã in cobrinhainicial:
       rabo = cobrinhainicial[len(cobrinhainicial) - 1][0:2]
       cobrinhainicial.append(rabo)
       winsound.PlaySound("Asterisk", winsound.SND_ASYNC)
       maçã1 = random.randint(0, 19)
       maçã2 = random.randint(0, 19)
       maçã = [maçã1, maçã2]
   if cobrinhainicial[0][0] > 19 or cobrinhainicial[0][0] < 0 or cobrinhainicial[0][1] > 19 or cobrinhainicial[0][1] < 0:
      print("You lost")
      break
   elif cobrinhainicial[0] in cobrinhainicial[1 : len(cobrinhainicial)]:
      print("You Lost.")
      break
   os.system('cls')
   for y in range(len(matriz)):
     for x in range(len(matriz[y])):
         if [y, x] in cobrinhainicial:
             matriz[y][x] = "🟩"
         elif [y, x] == maçã:
             matriz[y][x] = "🍎"
         else:
             matriz [y][x] = "⬛"
     print(matriz[y])
   print(f'Your score: {len(cobrinhainicial) - 3}')
   time.sleep(0.2)



