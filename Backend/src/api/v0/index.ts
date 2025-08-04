import { Router } from 'express';
import fileRouter from './file/file.routes';

const router = Router();

router.use('/file', fileRouter);

export default router;