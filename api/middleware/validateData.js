module.exports = function validateData(req, res, next) {
  if (!req.body || Object.keys(req.body).length === 0) {
    return res.status(400).json({ mensaje: 'Datos incompletos o vacíos' });
  }
  next();
};