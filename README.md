# Gestión de Artículos (CLI)

Aplicación de línea de comandos en Python para registrar, buscar, editar y eliminar artículos asociados a un presupuesto.

Requisitos
- Python 3.6+

Archivos
- `app.py`: aplicación principal (CLI).
- `storage.py`: almacenamiento simple basado en JSON (`data.json`).
- `data.json`: archivo de datos persistente.

Uso
1. Abrir terminal en la carpeta del proyecto.
2. Ejecutar:

```powershell
python app.py
```

Operaciones disponibles
- Registrar artículo: nombre, categoría, cantidad, precio unitario, descripción.
- Listar todos los artículos en formato tabulado.
- Buscar por nombre o categoría.
- Editar un artículo por `ID`.
- Eliminar por `ID` o por nombre (si no hay ambigüedad).

Notas
- Los datos se guardan en `data.json` en la misma carpeta.
- Los campos numéricos son validados; deje vacío en edición para mantener el valor actual.
