module.exports = function authKey(req, res, next) {
  const key = req.header('Clave-De-Autenticacion');
  if (!key || key !== process.env.API_KEY) {
    return res.status(401).json({ mensaje: 'Clave de autenticación inválida' });
  }
  next();
};