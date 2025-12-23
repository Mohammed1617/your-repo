-- create_customized_view_mapping.sql

CREATE TABLE customized_view_mapping (
    column_name VARCHAR(100) NOT NULL,
    ui_name VARCHAR(100) NOT NULL,
    filter VARCHAR(50) NOT NULL, -- search, dropdown, slider
    fields VARCHAR(255)[],       -- Array of strings
    is_default BOOLEAN DEFAULT FALSE,
    is_persist BOOLEAN DEFAULT FALSE,
    PRIMARY KEY (column_name)
);
