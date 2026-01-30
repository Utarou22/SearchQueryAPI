CREATE DATABASE IF NOT EXISTS `doc_management_system` DEFAULT CHARACTER SET utf8mb4;
USE `doc_management_system`;

CREATE TABLE user_master (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    user_email VARCHAR(60) NOT NULL,
    password VARBINARY(200) NOT NULL,
    user_name VARCHAR(100) NOT NULL,
    user_role INT,
    access_level INT,
    status ENUM('ACTIVE', 'INACTIVE', 'PENDING') NOT NULL,
    date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE access_level_master (
    access_level_id INT AUTO_INCREMENT PRIMARY KEY,
    access_level_name VARCHAR(40) NOT NULL,
    permission JSON,
    status ENUM('ACTIVE', 'INACTIVE', 'PENDING') NOT NULL,
    date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE role_master (
    role_id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(40) NOT NULL,
    date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE document_master (
    document_id INT AUTO_INCREMENT PRIMARY KEY,
    document_title VARCHAR(200) NOT NULL,
    document_date DATETIME NOT NULL,
    document_purpose TEXT,
    document_content LONGTEXT,
    status ENUM('ACTIVE', 'INACTIVE', 'PENDING') NOT NULL,
    file_name VARCHAR(200),
    file_path VARCHAR(255),
    date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE department_master (
    department_id INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(50) NOT NULL,
    status ENUM('ACTIVE', 'INACTIVE', 'PENDING') NOT NULL,
    date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE category_master (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL,
    status ENUM('ACTIVE', 'INACTIVE', 'PENDING') NOT NULL,
    date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE tag_master (
    tag_id INT AUTO_INCREMENT PRIMARY KEY,
    tag_name VARCHAR(50) NOT NULL,
    status ENUM('ACTIVE', 'INACTIVE', 'PENDING') NOT NULL,
    date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE log_master (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    table_name VARCHAR(100) NOT NULL,
    record_id INT NOT NULL,
    action ENUM('INSERT', 'UPDATE', 'DELETE') NOT NULL,
    old_data JSON,
    new_data JSON,
    modified_by INT NOT NULL,
    date_modified DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (modified_by) REFERENCES user_master(user_id)
);

CREATE TABLE link_user_access_level (
    user_access_level_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    access_level_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user_master(user_id),
    FOREIGN KEY (access_level_id) REFERENCES access_level_master(access_level_id)
);

CREATE TABLE link_user_role (
    user_role_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    role_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user_master(user_id),
    FOREIGN KEY (role_id) REFERENCES role_master(role_id)
);

CREATE TABLE link_user_document (
    user_document_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    document_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user_master(user_id),
    FOREIGN KEY (document_id) REFERENCES document_master(document_id)
);

CREATE TABLE link_document_category (
    document_category_id INT AUTO_INCREMENT PRIMARY KEY,
    document_id INT NOT NULL,
    category_id INT NOT NULL,
    FOREIGN KEY (document_id) REFERENCES document_master(document_id),
    FOREIGN KEY (category_id) REFERENCES category_master(category_id)
);

CREATE TABLE link_document_department (
    document_department_id INT AUTO_INCREMENT PRIMARY KEY,
    document_id INT NOT NULL,
    department_id INT NOT NULL,
    FOREIGN KEY (document_id) REFERENCES document_master(document_id),
    FOREIGN KEY (department_id) REFERENCES department_master(department_id)
);

CREATE TABLE link_document_tag (
    document_tag_id INT AUTO_INCREMENT PRIMARY KEY,
    document_id INT NOT NULL,
    tag_id INT NOT NULL,
    FOREIGN KEY (document_id) REFERENCES document_master(document_id),
    FOREIGN KEY (tag_id) REFERENCES tag_master(tag_id)
);
