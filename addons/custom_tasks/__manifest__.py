{
    "name": "Custom Tasks",
    "version": "1.0",
    "authot": "Dramos",
    "Category": "Tools",
    "Sumaray": "Resumen",
    "depends": ["base"],
    "application": True,  # ¡Esto lo hace visible en Apps!
    "instalable":True,
    "data": [
        "security/ir.models.access.cv",
        "views/task_views.xml"    
    ],
    "licese": "LGPL-3"
}