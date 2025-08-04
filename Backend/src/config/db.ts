import mysql from 'mysql2/promise';
import config from './index';

const pool = mysql.createPool({
    host: config.DB_HOST,
    user: config.DB_USER,
    password: config.DB_PASSWORD,
    database: config.DB_DATABASE,
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 100
});

pool.getConnection()
    .then(connection => {
        console.log('MySQL Database connected successfully!');
        connection.release();
    })
    .catch(err => {
        console.error('Failed to connect to MySQL Database :', err.message);
        process.exit(1);
    });

export default pool;