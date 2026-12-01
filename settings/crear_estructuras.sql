-- settings/crear_estructuras.sql
-- Estructura base de tablas para proyecto_informatico

CREATE DATABASE IF NOT EXISTS proyecto_informatico
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE proyecto_informatico;

-- 1. Usuarios y autenticación
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    activo TINYINT(1) NOT NULL DEFAULT 1,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 2. Catálogos de tecnologías y lenguajes
CREATE TABLE IF NOT EXISTS tecnologias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion VARCHAR(255) NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS lenguajes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion VARCHAR(255) NULL
) ENGINE=InnoDB;

-- 3. Habilidades del usuario (relaciones con tecnologías y lenguajes)
CREATE TABLE IF NOT EXISTS habilidades_tecnologias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    tecnologia_id INT NOT NULL,
    nivel VARCHAR(50) NULL,
    CONSTRAINT fk_hab_tec_usuario FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
    CONSTRAINT fk_hab_tec_tecnologia FOREIGN KEY (tecnologia_id) REFERENCES tecnologias(id) ON DELETE CASCADE,
    CONSTRAINT uq_usuario_tecnologia UNIQUE (usuario_id, tecnologia_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS habilidades_lenguajes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    lenguaje_id INT NOT NULL,
    nivel VARCHAR(50) NULL,
    CONSTRAINT fk_hab_len_usuario FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
    CONSTRAINT fk_hab_len_lenguaje FOREIGN KEY (lenguaje_id) REFERENCES lenguajes(id) ON DELETE CASCADE,
    CONSTRAINT uq_usuario_lenguaje UNIQUE (usuario_id, lenguaje_id)
) ENGINE=InnoDB;

-- 4. Proyectos y links
CREATE TABLE IF NOT EXISTS proyectos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    titulo VARCHAR(150) NOT NULL,
    descripcion TEXT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_proyectos_usuario FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS links (
    id INT AUTO_INCREMENT PRIMARY KEY,
    proyecto_id INT NOT NULL,
    etiqueta VARCHAR(100) NULL,
    url VARCHAR(500) NOT NULL,
    CONSTRAINT fk_links_proyecto FOREIGN KEY (proyecto_id) REFERENCES proyectos(id) ON DELETE CASCADE
) ENGINE=InnoDB;