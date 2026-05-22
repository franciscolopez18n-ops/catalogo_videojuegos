# Catálogo de Videojuegos

Nuestro proyecto desarrollado con Django consiste en una aplicación que permite registrar usuarios y, una vez los usuarios han iniciado sesión,  
añadir videojuegos al catalogo. Tambien pueden visualizar los detalles de los videojuegos agregados por otra persona ya que el catalogo de videojuegos es creado
por toda la comunidad de usuarios. Pero ningún usuario, a excepción del super usuario, puede editar o borrar los juegos de otro usuario. Los usuarios comunes solo podrán tener dominio para editar y borrar sobre sus propios juegos.

En resumen, la aplicación permite a los usuarios registrados gestionar un catálogo de videojuegos de forma segura ya que el resto de usuarios solo tendrán permiso de lectura sobre los videojuegos de otros usuarios, a excepción del super usuario el cual tendrá control total sobre el catalogo.

# Funcionalidades

- Registro e inicio de sesión de usuarios
- CRUD completo de videojuegos
- Visualización de detalles
- Edición y borrado de videojuegos (con un sistema de seguridad que solo permite estas acciones si eres o bien el autor o bien el super usuario)
- Sistema de permisos y seguridad
- Búsqueda de videojuegos para filtrar los videojuegos del catalogo
- Subida de imágenes
