#-*-coding:utf8;-*-
#qpy:3
#qpy:console

log = open("/sdcard/log.txt","a+")

import datetime
dicttot = []
dictpar = []
dicting = []
dictfecha = []
hoy = datetime.datetime.today()

log.seek(0)
num_lines = sum(1 for line in log)
print("\n" + str(num_lines) + " fecha(s) disponible(s) en el registro\n")

modo = input("Accion: ")

if modo == "r":
    obtenida = 0

    ultimas = input("Ultimas fechas a leer: ")
    if ultimas == "" or int(ultimas) > num_lines:
        ultimas = num_lines
        print("Se leera(n) " + str(ultimas) + " linea(s).")    
          
    if int(ultimas) <= num_lines:
        linea = num_lines - int(ultimas)
        log.seek(0)
        content = log.readlines()
        content = [x.strip() for x in content]
        print("\n*==FECHA=========PARCIAL====INGRESO==*")
        
        #obtener balances
        while linea < num_lines:
            obtenida = content[linea]
            print(obtenida)
            balancetemp = obtenida.split()
            dicttot.append(float(balancetemp[1]) + float(balancetemp[2]))
            dicting.append(float(balancetemp[2]))
            dictpar.append(float(balancetemp[1]))
            fechatemp = datetime.datetime.strptime(balancetemp[0],"%Y-%m-%d")
            dias = fechatemp.date()
            dictfecha.append(dias)
            linea += 1  
        lendicttot = float(len(dicttot))
        if lendicttot == 0:
           lendicttot = 1
        avrg = sum(dicttot) / lendicttot
	
        print("\nPromedio de balance: $", round(avrg))
        delta = []
        i = 0
        while i < (len(dicttot) -1):
            deltafechatemp = dictfecha[i+1] - dictfecha[i]
            dfecha = deltafechatemp.days
            if int(dfecha) == 0:
                dfecha = 1
            delta.append((dictpar[i+1] - dicttot[i])*7 / float(dfecha))
            i += 1 
        lendelta = float(len(delta))
        if lendelta == 0:
            lendelta = 1
        avrgdelta = sum(delta) / lendelta
        print("\nEgreso medio semanal: $" + str(round(-avrgdelta)))
        
        dinero_actual = dicttot[-1]
        print("\nDinero actual aproximado: $", dinero_actual)
    else:
        print("Parametro fuera de registro")
        
elif modo == "w" or modo == "":
    print("\n** Hoy es: " + str(hoy.date()))

    money = input("Balance: $")
    
    ingreso = input("Ultimo ingreso: $")
    if ingreso == "" or (not ingreso.isdigit()):
        ingreso = 0
    balance = str(hoy.date()) + "       " + str(money) + "       " + str(ingreso) + "\n"

    log.write(balance)
else:
    print("wat")


log.close()
