CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    registration_date DATE,
    source VARCHAR(50),
    device VARCHAR(20)
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name VARCHAR(150),
    price DECIMAL(10, 2)
);
