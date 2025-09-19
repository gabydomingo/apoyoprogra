encabezado = ["nombre", "legajo", "fecha"]

empleados = [
    ["Ana Pérez", 1001, "2022-03-15"],
    ["Juan Gómez", 1002, "2021-07-01"],
    ["Lucía Torres", 1003, "2023-01-20"],
    ["Martín López", 1004, "2020-11-05"],
    ["Sofía Ramírez", 1005, "2022-09-10"]
]


# salida = []
# for x in empleados:
#     datos_obte = []
#     for y in zip(encabezado, x):
#         datos_obte.append(y)
#     salida.append(datos_obte)
        


#salida = []
# for empleado in empleados:
#     datos_empleado = [x for x in zip(encabezado, x)]
#     salida.append(datos_empleado)

        
# salida = [[x for x in zip(encabezado, x)] for x in empleados]        
        
# salida_dic = [{x: y for  x, y in zip(encabezado, y)} for y in empleados  ]

salida = [[x for x in zip(encabezado, x)] for x in empleados if int(x[1] > 1003 and x[0].lower().startswith("m"))] 

print(salida)