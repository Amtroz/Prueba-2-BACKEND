const db = require("../config/firebase");

exports.getReportes = async (req, res) => {
  try {
    const snapshot = await db.collection("reportes").get();
    const arr = [];
    snapshot.forEach(doc => arr.push({ id: doc.id, ...doc.data() }));
    res.status(200).json(arr);
  } catch (error) {
    res.status(500).send("Error al obtener reportes: " + error.message);
  }
};

exports.getReporteById = async (req, res) => {
  try {
    const { id } = req.params;
    const doc = await db.collection("reportes").doc(id).get();
    if (!doc.exists) return res.status(404).json({ error: "Reporte no encontrado" });
    res.status(200).json({ id: doc.id, ...doc.data() });
  } catch (error) {
    res.status(500).send("Error al obtener reporte: " + error.message);
  }
};

exports.addReporte = async (req, res) => {
  try {
    const nuevo = req.body;
    const ref = await db.collection("reportes").add(nuevo);
    res.status(201).json({ id: ref.id });
  } catch (error) {
    res.status(500).send("Error al agregar reporte: " + error.message);
  }
};

exports.updateReporte = async (req, res) => {
  try {
    const { id } = req.params;
    const datos = req.body;
    await db.collection("reportes").doc(id).set(datos, { merge: true });
    res.json({ mensaje: "Reporte actualizado" });
  } catch (error) {
    res.status(500).send("Error al actualizar reporte: " + error.message);
  }
};

exports.deleteReporte = async (req, res) => {
  try {
    const { id } = req.params;
    await db.collection("reportes").doc(id).delete();
    res.json({ mensaje: "Reporte eliminado" });
  } catch (error) {
    res.status(500).send("Error al eliminar reporte: " + error.message);
  }
};