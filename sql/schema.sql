-- Active: 1792952282035@@127.0.0.1@3306@movie_library
CREATE DATABASE IF NOT EXISTS movie_library
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE movie_library;

CREATE TABLE IF NOT EXISTS users(
    user_id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
    username VARCHAR (50) UNIQUE NOT NULL,
    password_hash VARCHAR (255) NOT NULL,
    role ENUM ('USER', 'ADMIN') NOT NULL DEFAULT 'USER'
);

CREATE TABLE IF NOT EXISTS movies(
    movie_id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
    title VARCHAR (255) NOT NULL,
    director VARCHAR (255),
    release_year SMALLINT NOT NULL CHECK (release_year BETWEEN 1888 AND 2100),
    rating DECIMAL (3,1) CHECK (rating BETWEEN 0 AND 10),
    UNIQUE KEY movie_finder (title, release_year)
);

