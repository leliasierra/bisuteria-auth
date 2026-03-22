/**
 * @typedef {Object} User
 * @property {number} id
 * @property {string} username
 * @property {string} password
 */

import { z } from 'zod';

/**
 * @typedef {Object} UserInput
 * @property {string} username
 * @property {string} password
 */

export const userSchema = z.object({
  username: z.string().min(3, 'El usuario debe tener al menos 3 caracteres'),
  password: z.string().min(6, 'La contraseña debe tener al menos 6 caracteres'),
});
