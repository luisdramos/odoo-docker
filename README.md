https://hub.docker.com/_/odoo
https://www.youtube.com/watch?v=jzpp-sLP-gI

# Ejecucion en Poweshell o CMD 
mkdir odoo-docker 
cd odoo-docker

mkdir addons, postgresql\data

docker-compose up -d 

v799-i5bw-qphh



docker-compose down
docker-compose up -d

module
├── models
│   ├── *.py
│   └── __init__.py
├── data
│   └── *.xml
├── __init__.py
└── __manifest__.py


./scripts/fix-permissions.sh
docker-compose up -d