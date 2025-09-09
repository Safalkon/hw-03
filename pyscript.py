import sys
import os
import re
from datetime import datetime

if (sys.argv[1] == '-ping'): # Ecли -ping
    result=os.popen("ping -c 1 " + sys.argv[2]).read() # Делаем пинг по заданному адресу
    result=re.findall("time=(.*) ms", result) # Выдёргиваем из результата время
    print(result[0]) # Выводим результат в консоль
elif (sys.argv[1] == '-simple_print'): # Если simple_print
    print(sys.argv[2]) # Выводим в консоль содержимое sys.argv[2]
elif (sys.argv[1] == '1'):
    print("Сафронов Алексей Константинович") # Выводим ФИО в консоль
elif (sys.argv[1] == '2'):
    print(datetime.now().strftime('%Y-%m-%d %H:%M:%S')) # Выводим текущую дату в консоль
else: # Во всех остальных случаях
    print(f"unknown input: {sys.argv[1]}") # Выводим непонятый запрос в консоль