/**
 * @typedef {import('express').Express} Express
 * @typedef {import('express').Request} Request
 * @typedef {import('express').Response} Response
 */

import express from 'express';
import authRoutes from './routes/authRoutes.js';

/** @type {Express} */
const app = express();
const PORT = 3000;

app.use(express.json());

app.use('/api/auth', authRoutes);

/**
 * Endpoint raíz
 * @param {Request} req
 * @param {Response} res
 */
app.get('/', (req, res) => {
  res.json({ message: 'API Autenticación' });
});

app.listen(PORT, () => {
  console.log(`Servidor corriendo en http://localhost:${PORT}`);
});

export default app;
