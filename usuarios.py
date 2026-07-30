from mysqlconnection import connectToMySQL

class Usuario:
    #metodo cnstructor
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    #métodos para consultar datos ( LEER o READ)

    @classmethod
    def get_all(cls):
        #query
        query = "SELECT * FROM usuarios;"
        #enviamos la query

        resultados_query= connectToMySQL('esquema_usuarios').query_db(query)
        #obtenemos resultados

        lista_usuarios = []
        for elemento in resultados_query:
            lista_usuarios.append(cls(elemento))
        return lista_usuarios
    @classmethod
    def save(cls, datos):
        query = "INSERT INTO usuarios (nombre, apellido, email, created_at, updated_at) VALUES (%(nombre)s, %(apellido)s, %(email)s, NOW(), NOW());"
        return connectToMySQL('esquema_usuarios').query_db(query, datos)