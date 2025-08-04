import { Router } from 'express';
import { uploadFiles, getFilesByUuid } from './file.controller';
import { uploadMiddleware } from '../../../utils/multerConfig';

const router = Router();

// POST /api/v0/file/upload
// router.post('/upload', uploadMiddleware.single('myFile'), uploadFile);
router.post('/upload', uploadMiddleware.array('files', 5), uploadFiles);

// GET /api/v0/file/{uuid}
router.get('/:uuid', getFilesByUuid);

export default router;