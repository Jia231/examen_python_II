from validaciones import validar_campo, validar_fecha, validar_hora, validar_especialidad, conflicto_cita
from conexion import crear_conexion
from datetime import datetime, date

def agendar_cita():
    print("-------------Introduzca los datos-----------")
    nombre_completo = validar_campo("Nombre completo del paciente")
    cedula = validar_campo("Cédula")
    fecha_cita = validar_fecha()
    hora_cita = validar_hora()
    especialidad = validar_especialidad()
    if conflicto_cita(fecha_cita, hora_cita, especialidad) == False:
        guardar_cita_db(nombre_completo, cedula, fecha_cita, hora_cita, especialidad)
    else:
        print("No se pudo guardar la cita, hubo un conflicto en la hora")    


def guardar_cita_db(nombre_completo, cedula, fecha_cita, hora_cita, especialidad):
    conn = crear_conexion()
    cursor = conn.cursor()
    sql = "INSERT INTO lista_citas (nombre_completo, cedula, fecha_cita, hora_cita, especialidad) VALUES (%s, %s, %s, %s, %s)"
    data = (nombre_completo, cedula, fecha_cita, hora_cita, especialidad)
    cursor.execute(sql, data)
    conn.commit()
    cursor.close()
    conn.close()  
    
def modificar_cita():
    cedula = validar_campo("Cédula")
    conn = crear_conexion()
    cursor = conn.cursor()
    cursor.execute(f"""
        SELECT * FROM lista_citas WHERE cedula = {cedula}           
    """)   
    citas_encontradas = cursor.fetchall()[0]
    cita_db = {
        "id_cita": citas_encontradas[0],
        "nombre_completo": citas_encontradas[1],
        "cedula": citas_encontradas[2],
        "fecha_cita": citas_encontradas[3],
        "hora_cita": citas_encontradas[4],
        "especialidad": citas_encontradas[5]
    }
    nombre_completo = input(f"Nombre Completo: {cita_db["nombre_completo"]}")
    if nombre_completo == "":
        nombre_completo = cita_db["nombre_completo"]
    cedula = input(f"Cedula: {cita_db["cedula"]}")
    if cedula == "":
        cedula = cita_db["cedula"]

    while True:  
        try:  
            fecha_cita = input(f"Fecha Cita: {cita_db["fecha_cita"]}")
            if fecha_cita == "":
                fecha_cita = cita_db["fecha_cita"]
                break
            elif fecha_cita != "":
                fecha_cita = datetime.strptime(fecha_cita, "%d/%m/%Y").date()
                if fecha_cita <= datetime.now().date():
                    print("Por favor ingresa una fecha valida")
                else:
                    break    
            else:
                print("Digite una fecha valida")  
        except Exception:
                print("Por favor ingresa una fecha valida")  

    while True:
        try:
            hora_cita = input(f"Hora Cita: {cita_db["hora_cita"]}")
            if hora_cita == "":
                hora_cita = cita_db["hora_cita"] 
                break
            elif hora_cita != "":
                hora_cita =  datetime.strptime(hora_cita, "%H:%M")
                if hora_cita:
                    hora_cita = hora_cita.strftime("%H:%M") 
                    break
        except Exception:
                print("Por favor ingresa una fecha valida")
       
    while True:
        especialidades = []
        sql = "SELECT nombre_especialidad FROM especialidades"
        cursor.execute(sql)
        especialidades_db = cursor.fetchall()
        for e in especialidades_db:
            especialidades.append(e[0].lower())
        especialidad = input(f"Especialidad: {cita_db["especialidad"]}")
        if especialidad == "":
            especialidad = cita_db["especialidad"]
            break
        elif especialidad.lower() in especialidades:
            break
        else:
            print(f"Digite una especialidad de la lista {especialidades}")        
    
    cursor.execute(f"""
        UPDATE lista_citas
        SET nombre_completo = '{nombre_completo}',
            cedula = '{cedula}',
            fecha_cita = '{fecha_cita}',
            hora_cita = '{hora_cita}',
            especialidad = '{especialidad}'
        WHERE id = '{cita_db['id_cita']}';           
    """)   

    conn.commit()
    cursor.close()
    conn.close()      


def eliminar_cita():
    cedula = validar_campo("Cédula")
    conn = crear_conexion()
    cursor = conn.cursor()
    cursor.execute(f"""
        SELECT * FROM lista_citas WHERE cedula = {cedula}           
    """)   
    citas_encontradas = cursor.fetchall()[0]
    if len(citas_encontradas) > 1:
        cursor.execute(f"""
        DELETE FROM lista_citas WHERE id={citas_encontradas[0]}           
        """)      
        conn.commit()
    else:
        print("No se encontraron citas")
    cursor.close()
    conn.close()      

def visualizar_citas():
    citas = []
    conn = crear_conexion()
    cursor = conn.cursor()
    cursor.execute(f"""
        SELECT nombre_completo, 
                   cedula,
                   hora_cita,
                   especialidad,
                   STR_TO_DATE(fecha_cita, '%d/%m/%Y') AS fecha_cita
        FROM lista_citas ORDER BY fecha_cita DESC           
    """)   
    citas_encontradas = cursor.fetchall()
    for cita in citas_encontradas:
        citas.append(cita)
    cursor.close()
    conn.close()   
    print(citas if len(citas) > 1 else "No se encontraron citas")    

