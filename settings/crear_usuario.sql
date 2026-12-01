-- settings/crear_usuario.sql
-- Creación de usuario de aplicación para la base proyecto_informatico

CREATE DATABASE IF NOT EXISTS proyecto_informatico
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;


CREATE USER IF NOT EXISTS 'burpel_user'@'localhost' IDENTIFIED BY 'CambiarEstaClave2026!';
CREATE USER IF NOT EXISTS 'burpel_user'@'127.0.0.1' IDENTIFIED BY 'CambiarEstaClave2026!';

GRANT ALL PRIVILEGES ON proyecto_informatico.* TO 'burpel_user'@'localhost';
GRANT ALL PRIVILEGES ON proyecto_informatico.* TO 'burpel_user'@'127.0.0.1';

FLUSH PRIVILEGES;