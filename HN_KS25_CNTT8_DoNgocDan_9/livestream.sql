CREATE DATABASE livestream_db;
USE livestream_db;

CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description VARCHAR(255) 
);

CREATE TABLE products(
    id INT AUTO_INCREMENT PRIMARY KEY,
    sku VARCHAR(20) NOT NULL UNIQUE,
    name VARCHAR(200) NOT NULL,
    price DECIMAL(12,2) NOT NULL,
    stock_quantity INT ,
    category_id INT NOT NULL,
    CONSTRAINT fk_categories FOREIGN KEY(category_id) REFERENCES categories(id)
)
