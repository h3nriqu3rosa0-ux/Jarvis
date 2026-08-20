import random

moeda = ["Cara", "Coroa"]
cara = 0
coroa = 0


def caraoucoroajogo():

 cara = 0
 coroa = 0
 
 while True:
   print("╔══════════════════════════════════╗")
   print("║         CARA  OU  COROA          ║")
   print("╚══════════════════════════════════╝")

   print("Cara(1)")
   print("Coroa(2)")
   print("Historico(3)")
   print("Sair(4)")
   escolhadacoroa = input("Cara ou Coroa?:")


   if escolhadacoroa == "3":
      print(f"Cara:{cara}")
      print(f"Coroa:{coroa}")

   giradadamoeda = random.choice(moeda)
   print(f"caiu {giradadamoeda}")

   if giradadamoeda == "Cara":
      cara += 1
   elif giradadamoeda == "Coroa":
      coroa += 1
   
   if escolhadacoroa == "4":
      print("Encerrando")
      break
