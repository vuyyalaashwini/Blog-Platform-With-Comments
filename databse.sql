CREATE DATABASE blogdb;

USE blogdb;

CREATE TABLE users(
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    password VARCHAR(100)
);

CREATE TABLE posts(
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200),
    content TEXT
);

CREATE TABLE comments(
    id INT AUTO_INCREMENT PRIMARY KEY,
    post_id INT,
    comment TEXT
);