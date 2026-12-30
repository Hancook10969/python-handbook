'''
Escribe un programa que pida al usuario su nombre y apellido en una sola entrada (asume que pueden venir con espacios de más y mayúsculas desordenadas) y el dominio institucional (por ejemplo, "  UNI.PE  ").
'''

full_name = input("Escriba su nombre y apellido: ")
domain = input("Indique un dominio: ").strip().lower()

first, last = full_name.strip().title().split()
clean_name = f"{first} {last}"
print(f"Nombre normalizado: {clean_name}")
print(f"Correo generado: {first.lower()}.{last.lower()}@{domain}")
print(f"Longitud del nombre: {len(clean_name)} caracteres")