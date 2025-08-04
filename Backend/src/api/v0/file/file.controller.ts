import { Request, Response, NextFunction } from 'express';
import * as fileService from './file.service';
import { v4 as uuidv4 } from 'uuid';

// POST /api/v0/file/upload
export const uploadFiles = async (req: Request, res: Response, next: NextFunction) => {
    try {
        const files = req.files as Express.MulterS3.File[] | undefined;

        if (!files || files.length === 0) {
            return res.status(400).send('파일이 업로드되지 않았습니다.');
        }

        if (files.length !== 5) {
            return res.status(400).send('5개의 파일이 업로드되지 않았습니다.');
        }

        const sharedUuid = uuidv4();

        await fileService.processFileUploads(sharedUuid, files);

        res.status(201).json({
            message: `파일들이 성공적으로 업로드되었고 정보가 저장되었습니다.`,
            uuid: sharedUuid,
        });
    } catch (error) {
        next(error);
    }
};

// GET /api/v0/file/{uuid}
export const getFilesByUuid = async (req: Request, res: Response, next: NextFunction) => {
    try {
        const { uuid } = req.params;

        if (!uuid) {
            res.status(400).send('UUID가 제공되지 않았습니다.');
        }

        const fileUrls = await fileService.getAllFileUrlByUuid(uuid);

        if (!fileUrls || fileUrls.length === 0) {
            return res.status(404).send('해당 UUID를 가진 파일을 찾을 수 없습니다.');
        }

        res.status(200).json({
            uuid: uuid,
            fileUrls: fileUrls
        });
    } catch (error) {
        next(error);
    }
};