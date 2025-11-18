class Caja:
    def __init__(self, codigo, peso_kg, descripcion_carga, largo, ancho, altura):
        self.codigo = codigo
        self.peso_kg = peso_kg
        self.descripcion_carga = descripcion_carga
        self.largo = largo
        self.ancho = ancho
        self.altura = altura
    
    def __str__(self):
        return f"Caja [{self.codigo}] | Peso: {self.peso_kg} kg | Descripción: {self.descripcion_carga} | Dimensiones: {self.largo}x{self.ancho}x{self.altura} cm"


class Camion:
    def __init__(self, matricula, conductor, capacidad_kg, descripcion_carga, rumbo, velocidad):
        self.matricula = matricula
        self.conductor = conductor
        self.capacidad_kg = capacidad_kg
        self.descripcion_carga = descripcion_carga
        self.rumbo = rumbo if 1 <= rumbo <= 359 else 1
        self.velocidad = velocidad
        self.cajas = []
    
    def peso_total(self):
        """calcula el peso total de las cajas cargadas"""
        return sum(caja.peso_kg for caja in self.cajas)
    
    def add_caja(self, caja):
        """Añade una caja si no supera la capacidad máxima"""
        peso_actual = self.peso_total()
        if peso_actual + caja.peso_kg <= self.capacidad_kg:
            self.cajas.append(caja)
            print(f"✓ Caja {caja.codigo} añadida exitosamente")
        else:
            raise Exception(f"✗ Error: No se puede añadir la caja {caja.codigo}. Superaría la capacidad máxima ({self.capacidad_kg} kg). Peso actual: {peso_actual} kg, Peso caja: {caja.peso_kg} kg")
    
    def setVelocidad(self, nueva_velocidad):
        """establece una nueva velocidad"""
        if nueva_velocidad >= 0:
            self.velocidad = nueva_velocidad
            print(f"Velocidad del camión {self.matricula} establecida a {nueva_velocidad} km/h")
        else:
            print("La velocidad no puede ser negativa")
    
    def setRumbo(self, nuevo_rumbo):
        """Establece un nuevo rumbo"""
        if 1 <= nuevo_rumbo <= 359:
            self.rumbo = nuevo_rumbo
            print(f"Rumbo del camión {self.matricula} establecido a {nuevo_rumbo}°")
        else:
            print("El rumbo debe estar entre 1 y 359 grados")
    
    def claxon(self):
        """Toca el claxón"""
        print(f"🎺 Camión {self.matricula}: ¡piiiiiii!")
    
    def __str__(self):
        return f"""

       
|        
 INFORMACIÓN DEL CAMIÓN

 Matrícula: {self.matricula}
 Conductor: {self.conductor}
 Capacidad máxima: {self.capacidad_kg} kg
 Descripción de carga: {self.descripcion_carga}
 Rumbo: {self.rumbo}°
║ Velocidad: {self.velocidad} km/h
║ Número de cajas: {len(self.cajas)}
║ Peso total: {self.peso_total()} kg
║ Peso disponible: {self.capacidad_kg - self.peso_total()} kg

║ CAJAS CARGADAS:
"""+ \
        (f"\n║ {chr(10)+'║ '.join(str(caja) for caja in self.cajas)}\n" if self.cajas else "\n║ Sin cajas cargadas\n") + \
        """╚════════════════════════════════════════════════════"""


# PROGRAMA PRINCIPAL

print("=" * 70)
print("PROGRAMA DE GESTIÓN DE CAMIONES Y CAJAS")
print("=" * 70)

# Crear cajas para el primer camión
print("\n1. Creando cajas para el primer camión...")
caja1_c1 = Caja("CAJ001", 150, "Electrónica", 50, 40, 30)
caja2_c1 = Caja("CAJ002", 200, "Alimentos", 60, 50, 40)
caja3_c1 = Caja("CAJ003", 100, "Textiles", 40, 35, 25)

# Crear cajas para el segundo camión
print("2. Creando cajas para el segundo camión...")
caja1_c2 = Caja("CAJ004", 120, "Bebidas", 45, 38, 35)
caja2_c2 = Caja("CAJ005", 180, "Maquinaria", 70, 60, 50)
caja3_c2 = Caja("CAJ006", 160, "Libros", 55, 45, 40)

# Crear los camiones
print("3. Creando camiones...")
camion1 = Camion("ABC-1234", "Juan García", 1000, "Carga General", 45, 80)
camion2 = Camion("XYZ-5678", "María López", 900, "Transporte Especial", 270, 90)

# Añadir cajas iniciales
print("\n4. Añadiendo cajas iniciales a los camiones...")
print("\n--- Camión 1 ---")
try:
    camion1.add_caja(caja1_c1)
    camion1.add_caja(caja2_c1)
    camion1.add_caja(caja3_c1)
except Exception as e:
    print(f"Error: {e}")

print("\n--- Camión 2 ---")
try:
    camion2.add_caja(caja1_c2)
    camion2.add_caja(caja2_c2)
    camion2.add_caja(caja3_c2)
except Exception as e:
    print(f"Error: {e}")

# Imprimir información inicial
print("\n" + "=" * 70)
print("INFORMACIÓN INICIAL DE LOS CAMIONES")
print("=" * 70)
print(camion1)
print(camion2)

# Crear nuevas cajas para añadir
print("\n5. Creando nuevas cajas para añadir...")
caja4_c1 = Caja("CAJ007", 180, "Plástico", 55, 48, 35)
caja5_c1 = Caja("CAJ008", 120, "Metal", 50, 45, 30)

caja4_c2 = Caja("CAJ009", 140, "Cerámica", 48, 42, 38)
caja5_c2 = Caja("CAJ010", 170, "Vidrio", 65, 55, 45)
caja6_c2 = Caja("CAJ011", 90, "Papel", 40, 35, 28)

# Añadir nuevas cajas
print("\n6. Añadiendo nuevas cajas a los camiones...")
print("\n--- Añadiendo 2 cajas al Camión 1 ---")
try:
    camion1.add_caja(caja4_c1)
    camion1.add_caja(caja5_c1)
except Exception as e:
    print(f"Error: {e}")

print("\n--- Añadiendo 3 cajas al Camión 2 ---")
try:
    camion2.add_caja(caja4_c2)
    camion2.add_caja(caja5_c2)
    camion2.add_caja(caja6_c2)
except Exception as e:
    print(f"Error: {e}")

# Modificar velocidades y rumbos
print("\n7. Modificando velocidades y rumbos...")
print("\n--- Camión 1 ---")
camion1.setVelocidad(100)
camion1.setRumbo(120)

print("\n--- Camión 2 ---")
camion2.setVelocidad(85)
camion2.setRumbo(315)

# Tocar el claxón del segundo camión
print("\n8. Segundo camión toca el claxón:")
camion2.claxon()

# Imprimir información final
print("\n" + "=" * 70)
print("INFORMACIÓN FINAL DE LOS CAMIONES")
print("=" * 70)
print(camion1)
print(camion2)

print("\n" + "=" * 70)
print("FIN DEL PROGRAMA")
print("=" * 70)