-- Создание базы данных для приложения синусоидальной функции
CREATE DATABASE IF NOT EXISTS sinusoidal_db;
USE sinusoidal_db;

-- Создание таблицы для данных синусоидальной функции
CREATE TABLE IF NOT EXISTS sinusoidal_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    x FLOAT NOT NULL COMMENT 'Координата X',
    y FLOAT NOT NULL COMMENT 'Координата Y'
);

-- Показать структуру таблицы
DESCRIBE sinusoidal_data;
