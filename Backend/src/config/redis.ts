import Redis from 'ioredis';
import config from './index';

const redisClient = new Redis({
    host: config.REDIS_HOST,
    port: config.REDIS_PORT,
    password: config.REDIS_PASSWORD,

    retryStrategy: times => {
        const delay = Math.min(times * 50, 2000);
        return delay;
    },
    maxRetriesPerRequest: null
});

redisClient.on('connect', () => {
    console.log('Redis client connected successfully!');
});

redisClient.on('error', (err) => {
    console.error('Failed to connect to REDIS :', err.message);
});

export default redisClient;