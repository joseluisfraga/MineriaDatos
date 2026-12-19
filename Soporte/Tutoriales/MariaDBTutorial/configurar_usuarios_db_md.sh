#!/bin/bash

# Recorre los usuarios normales del sistema (UID >= 1000 y excluyendo 'nobody')
awk -F: '$3 >= 1000 && $1 != "nobody" {print $1}' /etc/passwd | while read USUARIO; do
    echo "Configurando usuario en MariaDB: $USUARIO"
    sudo mariadb -e "
        CREATE USER IF NOT EXISTS '${USUARIO}'@'localhost' IDENTIFIED VIA unix_socket;
        GRANT ALL PRIVILEGES ON \`${USUARIO}\\_%\`.* TO '${USUARIO}'@'localhost';
    "
done

sudo mariadb -e "FLUSH PRIVILEGES;"
echo "Listo. Todos los usuarios pueden crear bases de datos con el prefijo 'su_usuario_'."
