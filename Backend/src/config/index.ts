const config = {
    PORT: process.env.PORT || '3000',
    // AWS
    AWS_REGION: process.env.AWS_REGION as string,
    AWS_ACCESS_KEY_ID: process.env.AWS_ACCESS_KEY_ID as string,
    AWS_SECRET_ACCESS_KEY: process.env.AWS_SECRET_ACCESS_KEY as string,
    S3_BUCKET_NAME: process.env.S3_BUCKET_NAME as string,

    // REDIS
    REDIS_HOST: process.env.REDIS_HOST as string,
    REDIS_PORT: parseInt(process.env.REDIS_PORT || '6379', 10),
    REDIS_PASSWORD: process.env.REDIS_PASSWORD as string,

    // MySQL
    DB_HOST: process.env.DB_HOST as string,
    DB_USER: process.env.DB_USER as string,
    DB_PASSWORD: process.env.DB_PASSWORD as string,
    DB_DATABASE: process.env.DB_DATABASE as string,
};

for (const key of ['AWS_REGION', 'AWS_ACCESS_KEY_ID', 'AWS_SECRET_ACCESS_KEY', 'S3_BUCKET_NAME', 'REDIS_HOST', 'REDIS_PORT', 'REDIS_PASSWORD', 'DB_HOST', 'DB_USER', 'DB_PASSWORD', 'DB_DATABASE']) {
    if (!config[key as keyof typeof config]) {
        console.error(`Error: Environment variable ${key} is not set.`);
        process.exit(1);
    }
}

export default config;