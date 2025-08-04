import { Request, Response, NextFunction } from 'express';

export const errorHandler = (err: any, req: Request, res: Response, next: NextFunction) => {
    console.error(err.stack);

    if (err.name === 'MulterError') {
        return res.status(400).send(`파일 업로드 에러: ${err.message}`);
    }

    const statusCode = err.statusCode || 500;
    const message = err.message || '서버 내부 에러가 발생했습니다.';
    res.status(statusCode).json({
        success: false,
        message: message,
    });
};