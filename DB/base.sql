USE file3d;

CREATE TABLE files (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    uuid VARCHAR(255) NOT NULL,
    file_0_url VARCHAR(2048) NOT NULL,
    file_1_url VARCHAR(2048) NOT NULL,
    file_2_url VARCHAR(2048) NOT NULL,
    file_3_url VARCHAR(2048) NOT NULL,
    file_4_url VARCHAR(2048) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    expiration_date DATETIME,
    UNIQUE INDEX idx_uuid (uuid)
);