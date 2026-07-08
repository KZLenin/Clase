import sys
from collections import Counter
from datetime import datetime

filename = sys.argv[1]

inicio_laboral = datetime.strptime("08:00:00", "%H:%M:%S").time()
fin_laboral = datetime.strptime("18:00:00", "%H:%M:%S").time()

usuarios_fuera_de_horario = []

with open(filename, 'r') as f:
    for line in f:

        parts = line.strip().split()
        if len(parts) >= 4:
            hora_str = parts[1]
            usuario = parts[2]          
          
            hora_obj = datetime.strptime(hora_str, "%H:%M:%S").time()

            if hora_obj < inicio_laboral or hora_obj > fin_laboral:
                usuarios_fuera_de_horario.append(usuario)

counts = Counter(usuarios_fuera_de_horario)

with open(f"{filename}.out", 'w') as out:
    for word, count in counts.items():
        out.write(f"{word} {count}\n")