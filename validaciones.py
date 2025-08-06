from datetime import datetime, date
from conexion import crear_conexion

def validar_campo(texto_a_mostrar):
    while True:
        dato = input(texto_a_mostrar)
        if len(dato) == 0:
            print("Por favor ingrese un texto valido")
        else:
            break 
    return dato       

def validar_fecha():   
    while True:
        try:
            fecha_ingresada = input("Fecha dd/mm/yyyy")
            fecha_cita = datetime.strptime(fecha_ingresada, "%d/%m/%Y").date()
            if fecha_cita <= datetime.now().date():
                print("Por favor ingresa una fecha valida")
            else:
                break
        except Exception:
                print("Por favor ingresa una fecha valida")
    return fecha_ingresada  

def validar_hora():   
    while True:
        try:
            hora_ingresada = input("Hora (formato 24 horas)")
            hora_cita =  datetime.strptime(hora_ingresada, "%H:%M")
            if hora_cita:
                 break
        except Exception:
                print("Por favor ingresa una fecha valida")
    return hora_cita.strftime("%H:%M")      

def validar_especialidad():
    while True:
        especialidades = []  
        conn = crear_conexion()
        sql = "SELECT nombre_especialidad FROM especialidades"
        cursor = conn.cursor()
        cursor.execute(sql)
        especialidades_db = cursor.fetchall()
        for e in especialidades_db:
            especialidades.append(e[0].lower())
        cursor.close()
        conn.close()      
        especialidad = input(f"Seleccione una especialidad de ({especialidades})") 
        if especialidad.lower() not in especialidades:
             print("Digite una especialidad valida")
        else:
             break
    return especialidad         

def conflicto_cita(fecha, hora, especialidad):
    conn = crear_conexion()
    cursor = conn.cursor()
    cursor.execute(f"""
        SELECT * FROM lista_citas WHERE fecha_cita = '{fecha}' AND
        hora_cita = '{hora}' AND especialidad = '{especialidad}';           
    """)
    cita_encontrada = cursor.fetchall()
    conn.close() 
    cursor.close()
    if len(cita_encontrada) > 0:
         return True
    else:
         return False
