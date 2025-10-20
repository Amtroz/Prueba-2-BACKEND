const db = require("../config/firebase");

exports.getSalas = async (req, res) => {
  try {
    const snapshot = await db.collection("salas").get();
    const arr = [];
    snapshot.forEach(doc => arr.push({ id: doc.id, ...doc.data() }));
    res.status(200).json(arr);
  } catch (error) {
    res.status(500).send("Error al obtener salas: " + error.message);
  }
};

exports.getSalaById = async (req, res) => {
  try {
    const { id } = req.params;
    const doc = await db.collection("salas").doc(id).get();
    if (!doc.exists) return res.status(404).json({ error: "Sala no encontrado" });
    res.status(200).json({ id: doc.id, ...doc.data() });
  } catch (error) {
    res.status(500).send("Error al obtener sala: " + error.message);
  }
};

exports.addSala = async (req, res) => {
  try {
    const nuevo = req.body;
    const ref = await db.collection("salas").add(nuevo);
    res.status(201).json({ id: ref.id });
  } catch (error) {
    res.status(500).send("Error al agregar sala: " + error.message);
  }
};

exports.updateSala = async (req, res) => {
  try {
    const { id } = req.params;
    const datos = req.body;
    await db.collection("salas").doc(id).set(datos, { merge: true });
    res.json({ mensaje: "Sala actualizado" });
  } catch (error) {
    res.status(500).send("Error al actualizar sala: " + error.message);
  }
};

exports.deleteSala = async (req, res) => {
  try {
    const { id } = req.params;
    await db.collection("salas").doc(id).delete();
    res.json({ mensaje: "Sala eliminado" });
  } catch (error) {
    res.status(500).send("Error al eliminar sala: " + error.message);
  }
};