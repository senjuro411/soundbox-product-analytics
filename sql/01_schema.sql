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
CREATE TABLE events (
    event_id INTEGER PRIMARY KEY,
    user_id INTEGER REFERENCES users(user_id),
    event_type VARCHAR(30),
    product_id INTEGER REFERENCES products(product_id),
    event_time TIMESTAMP
);
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    user_id INTEGER REFERENCES users(user_id),
    order_time TIMESTAMP
);
CREATE TABLE order_items (
    order_id INTEGER REFERENCES orders(order_id),
    product_id INTEGER REFERENCES products(product_id),
    quantity INT,
    price DECIMAL(10, 2),
    PRIMARY KEY (order_id, product_id)
);
