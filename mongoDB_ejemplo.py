from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import getpass

def conectar_mongo():
    """
    Solicita URI y contraseña al usuario, realiza el reemplazo del placeholder
    y devuelve el cliente de MongoDB conectado.
    """
    print("Por favor ingresa tu cadena de conexión (URI) de MongoDB.")
    print("Se reemplazará <db_password> (o <password>) por la contraseña que ingreses.")
    uri = input("URI: ")
    password = getpass.getpass("Password: ")

    # Reemplazo de placeholders comunes
    if "<db_password>" in uri:
        uri = uri.replace("<db_password>", password)
    elif "<password>" in uri:
        uri = uri.replace("<password>", password)
    elif "<contrasena>" in uri:
        uri = uri.replace("<contrasena>", password)
    
    try:
        client = MongoClient(uri)
        # Intentamos obtener información del servidor para verificar la conexión
        client.admin.command('ping')
        print("¡Conexión exitosa a MongoDB!")
        return client
    except ConnectionFailure as e:
        print(f"No se pudo conectar a MongoDB: {e}")
        raise e
    except Exception as e:
        print(f"Ocurrió un error: {e}")
        raise e
