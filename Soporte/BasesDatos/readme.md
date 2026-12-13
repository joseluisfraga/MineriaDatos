# Maria DB

## Datos de acceso

- Usuario: root
- Clave: linasan.*
- Entrar como root: mariadb -u root -p

## Creación de una base de datos

1. CREATE DATABASE IF NOT EXISTS md CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
1. SHOW DATABASE;

## Creación de Usuarios

1. CREATE USER IF NOT EXISTS 'joseluis'@'localhost' IDENTIFIED BY 'lina7901';
1. GRANT ALL PRIVILEGES ON md.* TO 'joseluis'@'localhost';
1. FLUSH PRIVILEGES;

mariadb -u alumno_md -p