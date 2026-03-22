import { Router } from 'express';
import { login, register } from '../controllers/authController.js';

/** @type {import('express').Router} */
const router = Router();

router.post('/login', login);
router.post('/register', register);

export default router;
