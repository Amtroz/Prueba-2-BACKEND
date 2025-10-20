const db = require("../config/firebase");

exports.getPrestamos = async (req, res) => {
  try {
    const snapshot = await db.collection("prestamos").get();
    const arr = [];
    snapshot.forEach(doc => arr.push({ id: doc.id, ...doc.data() }));
    res.status(200).json(arr);
  } catch (error) {
    res.status(500).send("Error al obtener prestamos: " + error.message);
  }
};

exports.getPrestamoById = async (req, res) => {
  try {
    const { id } = req.params;
    const doc = await db.collection("prestamos").doc(id).get();
    if (!doc.exists) return res.status(404).json({ error: "Prestamo no encontrado" });
    res.status(200).json({ id: doc.id, ...doc.data() });
  } catch (error) {
    res.status(500).send("Error al obtener préstamo: " + error.message);
  }
};

exports.addPrestamo = async (req, res) => {
  try {
    const nuevo = req.body;
    const ref = await db.collection("prestamos").add(nuevo);
    res.status(201).json({ id: ref.id });
  } catch (error) {
    res.status(500).send("Error al agregar préstamo: " + error.message);
  }
};

exports.updatePrestamo = async (req, res) => {
  try {
    const { id } = req.params;
    const datos = req.body;
    await db.collection("prestamos").doc(id).set(datos, { merge: true });
    res.json({ mensaje: "Prestamo actualizado" });
  } catch (error) {
    res.status(500).send("Error al actualizar préstamo: " + error.message);
  }
};

exports.deletePrestamo = async (req, res) => {
  try {
    const { id } = req.params;
    await db.collection("prestamos").doc(id).delete();
    res.json({ mensaje: "Prestamo eliminado" });
  } catch (error) {
    res.status(500).send("Error al eliminar préstamo: " + error.message);
  }
};