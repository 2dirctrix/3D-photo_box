import express from 'express';
import cors from 'cors';
import apiV0Router from './api/v0';
import { errorHandler } from './middlewares/errorHandler';

const app = express();

// app.use(cors());
app.use(cors({
  origin: ['http://127.0.0.1:5500', 'http://127.0.0.1:8080', 'http://127.0.0.1:5173', 'http://192.168.100.157:5173'],
  methods: ['GET', 'POST', 'PUT', 'DELETE'],
  allowedHeaders: ['Content-Type', 'Authorization']
}));
app.use(express.json());

// API
app.use('/api/v0', apiV0Router);

// ErrorHandler
app.use(errorHandler);

export default app;
