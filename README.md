# API Agenda de Eventos

API REST hecha con Django REST Framework y JWT para la Evaluación 4 de Programación Back End. Se conecta con el front de Next.js entregado por el profesor.

## Requisitos

- Python 3
- Node.js (solo para el front)

## Cómo ejecutarla

1. Crear y activar el entorno virtual:

```
python -m venv env
.\env\Scripts\activate
```

2. Instalar las librerías:

```
python -m pip install -r requirements.txt
```

3. Crear la base de datos (SQLite) e iniciar el servidor:

```
python manage.py migrate
python manage.py runserver
```

La API queda en `http://127.0.0.1:8000/api/v1`.

## Rutas

| Ruta | Métodos | Quién puede |
|---|---|---|
| `/auth/register/` | POST | Cualquiera |
| `/auth/token/` | POST | Cualquiera |
| `/auth/token/refresh/` | POST | Cualquiera |
| `/auth/profile/` | GET | Usuario con sesión |
| `/categorias/` y `/categorias/{id}/` | GET, POST, PUT, PATCH, DELETE | Lectura pública, el resto con sesión |
| `/etiquetas/` | GET, POST | Lectura pública, crear con sesión |
| `/eventos/` y `/eventos/{id}/` | GET, POST, PUT, PATCH, DELETE | Lectura pública, el resto con sesión; solo el organizador edita o elimina |

Parámetros de `/eventos/`: `page`, `page_size` (máximo 50), `search`, `ordering`, `categoria` y `mios=1`.

## Reglas

- Los errores se devuelven en JSON.
- Una categoría con eventos asociados no se puede eliminar (responde 409).
- El token de acceso dura 30 minutos y el de renovación 1 día.

## Probar con el front

1. En la carpeta del front, copiar `env.local.example` como `.env.local`.
2. Ejecutar `npm install` y `npm run dev`.
3. Abrir `http://localhost:3000/diagnostico` con la API encendida.

## Uso de IA

- Herramienta: Claude (Anthropic).
- Para qué se usó: generar la base del proyecto y el código de la API a partir de la pauta y del contrato del front, y explicar el código para poder defenderlo.
- En qué partes: la estructura del proyecto Django, los modelos, los serializers, los viewsets, los permisos, la paginación, las rutas, la configuración de JWT y CORS, el README y el archivo de pruebas `pruebas.http`.
- Qué se corrigió o ajustó: se simplificaron las etiquetas y el borrado de categorías para ceñirse a lo visto en clase. La API se probó con la página de diagnóstico (56 de 56 verificaciones) y a mano, con dos usuarios, comprobando el 403 al editar un evento ajeno y el 409 al eliminar una categoría con eventos.
