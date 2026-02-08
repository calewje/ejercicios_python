#Ejercicio 1
registro1:tuple = ("Ana","Enero","Laptop","2","15000")
registro2:tuple = ("Luis","Enero","Mouse","10","250")
registro3:tuple = ("Ana","Febrero","Laptop","1","15000")
registro4:tuple = ("Luis","Febrero","Teclado","5","800")
registro5:tuple = ("Ana","Enero","Mouse","3","250")

lista_registro= [registro1,registro2,registro3,registro4,registro5]
lista_venta = []

for i in lista_registro:
    lista_venta.append({
        "nombre": i[0],
        "mes": i[1],
        "producto": i[2],
        "cantidad": int(i[3]),
        "precio_unitario": float(i[4])
    })

productos_vendiso = set()
mayor_venta = 0
mayor_ingreso = {}

ingresos_mes = {}

for i in lista_venta:
    total = i["cantidad"] * i["precio_unitario"]

    productos_vendiso.add(i["producto"])

    mayor_venta += total

    if i["nombre"] == "Ana":
        mayor_ingreso["Ana"] = mayor_ingreso.get("Ana", 0) + total
    elif i["nombre"] == "Luis":
        mayor_ingreso["Luis"] = mayor_ingreso.get("Luis", 0) + total

    if i["mes"] == "Enero":
        ingresos_mes["Enero"] = ingresos_mes.get("Enero", 0) + total
    elif i["mes"] == "Febrero":
        ingresos_mes["Febrero"] = ingresos_mes.get("Febrero", 0) + total

vendedor_mayor = ""
mayor = 0

for vendedor in mayor_ingreso:
    if mayor_ingreso[vendedor] > mayor:
        mayor = mayor_ingreso[vendedor]
        vendedor_mayor = vendedor

print(f"Los productos vendidos son: {productos_vendiso}")
print(f"El ingreso total es: {mayor_venta}")
print(f"Ingresos por vendedor: {mayor_ingreso}")
print(f"Ingresos por mes: {ingresos_mes}")
print(f"Vendedor con mayor ingreso: {vendedor_mayor}")


""" -------------------------------------------------------- """
#Ejercicio 2

asistencias = [
    ("Matemáticas", "Juan", "2024-09-01"),
    ("Matemáticas", "Ana", "2024-09-01"),
    ("Física", "Juan", "2024-09-01"),
    ("Matemáticas", "Juan", "2024-09-02"),
    ("Física", "Ana", "2024-09-02")
]

materias = {}
asistencia_alumno = {}

for i in asistencias:
    materia = i[0]
    alumno = i[1]
    fecha = i[2]

    materias[materia] = materias.get(materia, set())
    materias[materia].add(alumno)

    asistencia_alumno[alumno] = asistencia_alumno.get(alumno, set())
    asistencia_alumno[alumno].add(fecha)

mayor = 0
alumno_mayor = ""

for alumno in asistencia_alumno:
    if len(asistencia_alumno[alumno]) > mayor:
        mayor = len(asistencia_alumno[alumno])
        alumno_mayor = alumno

print("Alumnos por materia:", materias)
print("Asistencias por alumno:", asistencia_alumno)
print("Alumno con más asistencias:", alumno_mayor)



""" -------------------------------------------------------- """
#Ejercicio 3
inventario = [
    {"producto": "Laptop", "categoria": "Electrónica", "stock": 5},
    {"producto": "Mouse", "categoria": "Electrónica", "stock": 25},
    {"producto": "Silla", "categoria": "Muebles", "stock": 2},
    {"producto": "Escritorio", "categoria": "Muebles", "stock": 0}
]

categorias = {}
agotados = set()
stock_bajo = []

for item in inventario:
    categoria = item["categoria"]
    producto = item["producto"]
    stock = item["stock"]

    categorias[categoria] = categorias.get(categoria, [])
    categorias[categoria].append(producto)

    if stock == 0:
        agotados.add(producto)

    if stock < 5:
        stock_bajo.append(producto)

total_categoria = {}
for c in categorias:
    total_categoria[c] = len(categorias[c])

print("Productos por categoría:", categorias)
print("Productos agotados:", agotados)
print("Stock menor a 5:", tuple(stock_bajo))
print("Total por categoría:", total_categoria)



""" -------------------------------------------------------- """
#Ejercicio 4
logs = [
    ("192.168.1.1", "/home", "Chrome"),
    ("192.168.1.2", "/login", "Firefox"),
    ("192.168.1.1", "/dashboard", "Chrome"),
    ("192.168.1.3", "/home", "Edge"),
    ("192.168.1.2", "/home", "Firefox")
]

ip_urls = {}
visitas_url = {}
navegadores = {}
ips = set()

for log in logs:
    ip = log[0]
    url = log[1]
    nav = log[2]

    ip_urls[ip] = ip_urls.get(ip, set())
    ip_urls[ip].add(url)

    visitas_url[url] = visitas_url.get(url, 0) + 1
    navegadores[nav] = navegadores.get(nav, 0) + 1

    ips.add(ip)

mayor = 0
nav_mayor = ""

for n in navegadores:
    if navegadores[n] > mayor:
        mayor = navegadores[n]
        nav_mayor = n

print("URLs por IP:", ip_urls)
print("Visitas por URL:", visitas_url)
print("Navegador más usado:", nav_mayor)
print("IPs únicas ordenadas:", sorted(list(ips)))


""" -------------------------------------------------------- """
#ejercicio 5

partidas = [
    ("Alex", "Bosque", 120),
    ("Luis", "Desierto", 90),
    ("Alex", "Bosque", 150),
    ("Ana", "Ciudad", 200),
    ("Luis", "Bosque", 110)
]

puntos_jugador = {}
conteo_jugador = {}
mapas = set()
puntos_mapa = {}

for i in partidas:
    jugador = i[0]
    mapa = i[1]
    puntos = i[2]

    puntos_jugador[jugador] = puntos_jugador.get(jugador, 0) + puntos
    conteo_jugador[jugador] = conteo_jugador.get(jugador, 0) + 1

    mapas.add(mapa)
    puntos_mapa[mapa] = puntos_mapa.get(mapa, 0) + puntos

promedios = {}
for i in puntos_jugador:
    promedios[i] = puntos_jugador[i] / conteo_jugador[i]

mayor = 0
mapa_mayor = ""

for m in puntos_mapa:
    if puntos_mapa[m] > mayor:
        mayor = puntos_mapa[m]
        mapa_mayor = m

print("Puntos por jugador:", puntos_jugador)
print("Mapas jugados:", mapas)
print("Promedio por jugador:", promedios)
print("Mapa con más puntos:", mapa_mayor)
