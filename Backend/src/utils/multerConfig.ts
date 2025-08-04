import multer from 'multer';
import multerS3 from 'multer-s3';
import { s3Client } from '../config/aws';
import config from '../config';

if (!config.S3_BUCKET_NAME) {
    console.error("S3_BUCKET_NAME is not defined in environment variables.");
    process.exit(1);
}

export const uploadMiddleware = multer({
    storage: multerS3({
        s3: s3Client,
        bucket: config.S3_BUCKET_NAME,
        metadata: function (req, file, cb) {
            cb(null, { fieldName: file.fieldname });
        },
        key: function (req, file, cb) {
            cb(null, `${Date.now().toString()}-${file.originalname}`);
        }
    }),
    limits: { fileSize: 100 * 1024 * 1024 }
});