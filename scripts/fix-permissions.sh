#!/bin/bash

# Configuración sensible a Docker/Odoo
ADDONS_PATH="./addons"
ODOO_USER="odoo"
ODOO_UID=101
ODOO_GID=101

echo "🔧 Corrigiendo permisos para Odoo..."

# 1. Aplicar permisos seguros
find "$ADDONS_PATH" -type d -exec chmod 755 {} \;  # Directorios: rx para todos, w para dueño
find "$ADDONS_PATH" -type f -exec chmod 644 {} \;  # Archivos: r para todos, w para dueño

# 2. Cambiar ownership (evita usar root)
chown -R "$USER:$USER" "$ADDONS_PATH"

# 3. Permisos especiales para Docker (opcional para WSL2/Linux)
if [ "$OSTYPE" = "linux-gnu" ]; then
    echo "🖥️  Sistema Linux detectado, aplicando permisos para Docker..."
    setfacl -Rm u:$ODOO_USER:rwx "$ADDONS_PATH"
    setfacl -Rdm u:$ODOO_USER:rwx "$ADDONS_PATH"
fi

echo "✅ Permisos corregidos. Listo para docker-compose up!"