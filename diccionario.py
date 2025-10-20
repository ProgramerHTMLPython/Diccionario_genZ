import time

meme_dict = {
    "CRINGE": "Algo raro o embarazoso.",
    "LOL": "Algo gracioso.",
    "XD": "Algo similar a :).",
    "F": "Mostrar respeto o tristeza (F por ti).",
    "NPC": "Personaje que no tiene mente propia (Non-Playable Character).",
    "RIZZ": "Persona con don para coquetear.",
    "GIGACHAD": "Hombre extremadamente seguro, fuerte o 'perfecto' (en actitud o apariencia).",
    "FUNA": "Exponer públicamente a alguien (real o no).",
    "POV": "Significa 'desde mi punto de vista' (Point of View).",
    "SUS": "Actitud sospechosa.",
    "SIGMA": "Persona fuerte o 'lobo solitario'.",
    "FYP": "Recomendaciones para ti, usado más en TikTok (For You Page).",
    "GG": "Felicitar por un buen juego (Good Game)."
}

print("Hola")
print("Bienvenido")
time.sleep(0.5)
print()
print("En este diccionario de la Gen Z, puedes buscar palabras que usan los jóvenes de ahora.")
time.sleep(1)
print()
print("Puedes buscar palabras como XD, GG, entre otras, con sus significados para entenderlas fácilmente y (si aplica) su forma abreviada.")
time.sleep(2)
print()

palabra = input("Escribe una palabra de esta generación que no entiendes (¡CON MAYÚSCULAS!): ")

if palabra in meme_dict:
    print("Significado de " + palabra + ": " + meme_dict[palabra])
else:
    print("Revise la escritura o la palabra ingresada.")
