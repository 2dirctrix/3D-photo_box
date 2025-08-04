import express, { Request, Response } from "express";
import multer from "multer";
import { S3Client } from "@aws-sdk/client-s3";
import multerS3 from "multer-s3";
import cors from 'cors';
import dotenv from 'dotenv';

dotenv.config()

const app = express();
const port = 3000;

const s3 = new S3Client({
    region: process.env.AWS_REGION,
    credentials: {
        accessKeyId: process.env.AWS_ACCESS_KEY_ID as string,
        secretAccessKey: process.env.AWS_SECRET_ACCESS_KEY as string,
    }
});

const S3_BUCKET_NAME = process.env.S3_BUCKET_NAME;

if (!S3_BUCKET_NAME) {
    console.error("S3_BUCKET_NAME is not defined in environment variables.");
    process.exit(1);
}

// const uploadDir = 'uploads';
// if (!fs.existsSync(uploadDir)) {
//     fs.mkdirSync(uploadDir);
// }

app.use(cors());
// app.use(express.static(uploadDir));

const upload = multer({
    storage: multerS3({
        s3: s3,
        bucket: S3_BUCKET_NAME,
        metadata: function (req, file, cb) {
            cb(null, { fieldName: file.fieldname });
        },
        key: function (req, file, cb) {
            cb(null, Date.now().toString() + '-' + file.originalname);
        }
    }),
    limits: { fileSize: 100 * 1024 * 1024 }
});

// const storage = multer.diskStorage({
//     destination: function (req, file, cb) {
//         cb(null, uploadDir);
//     },
//     filename: function (req, file, cb) {
//         cb(null, file.originalname);
//     }
// });

// const upload = multer({
//     storage: storage,
//     limits: {fileSize: 100 * 1024 * 1024}
// });

app.get('/', (req: Request, res: Response) => {
    res.send(`
        <!DOCTYPE html>
        <html lang="ko">
        <head>
            <meta charset="UTF-8">
            <title> model 파일 업로드 </title>
        </head>
        <body>
            <h1>업로드</h1>
            <form action="/upload" method="post" enctype="multipart/form-data">
                <input type="file" name="myFile">
                <button type="submit">업로드</button>
            </form>
        </body>
        </html>
    `);
});

app.post('/upload', upload.single('myFile'), (req: Request, res: Response) => {
    // const file = req.file as Express.Multer.File | undefined;
    const file = req.file as Express.MulterS3.File | undefined;

    if (!file) {
        return res.status(404).send('잘못된 요청입니다.');
    }
    res.send(`성공적으로 업로드 되었습니다. ${file.location}`);
});

app.listen(port, () => {
    console.log("실행 중...");
})