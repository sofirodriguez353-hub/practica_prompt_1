# Family Bank Blog

Aplicación Django simple para gestionar cuentas bancarias de una unidad familiar con CRUD y registro de movimientos.

## Funcionalidades
- Crear, editar y eliminar cuentas.
- Registrar depósitos y retiros.
- Actualizar el saldo automáticamente.
- Ver historial de movimientos por cuenta.

## Requisitos
- Python 3.13+
- Django 6.0+

## Ejecutar localmente
```bash
python -m venv .venv
.venv\Scripts\activate
pip install Django
python manage.py migrate
python manage.py runserver
```

Abrir http://127.0.0.1:8000/
