> Odoo:18.0

# Descripcion del Proyecto
Demo Odoo 18

# Requisitos 

Dcoker 4.43.2

# Estructura de modelos 
```
module
├── models
│   ├── *.py
│   └── __init__.py
├── data
│   └── *.xml
├── views
│   └── *.xml
├── __init__.py
└── __manifest__.py
```

> [!IMPORTANT]
> Activar Docker 
```
  docker-compose up -d
```

> [!IMPORTANT]
> Desactivar DOcker 
```  
  docker-compose down -v
```

> [!WARNING]
> Asignacion de permisos correctamente scripts/fix-permissions.sh

https://hub.docker.com/_/odoo
https://www.youtube.com/watch?v=jzpp-sLP-gI
