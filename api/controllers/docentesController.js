const db = require("../config/firebase");

exports.getDocentes = async (req, res) => {
  try {
    const snapshot = await db.collection("docentes").get();
    const arr = [];
    snapshot.forEach(doc => arr.push({ id: doc.id, ...doc.data() }));
    res.status(200).json(arr);
  } catch (error) {
    res.status(500).send("Error al obtener docentes: " + error.message);
  }
};

exports.getDocenteById = async (req, res) => {
  try {
    const { id } = req.params;
    const doc = await db.collection("docentes").doc(id).get();
    if (!doc.exists) return res.status(404).json({ error: "Docente no encontrado" });
    res.status(200).json({ id: doc.id, ...doc.data() });
  } catch (error) {
    res.status(500).send("Error al obtener docente: " + error.message);
  }
};

exports.addDocente = async (req, res) => {
  try {
    const nuevo = req.body;
    const ref = await db.collection("docentes").add(nuevo);
    res.status(201).json({ id: ref.id });
  } catch (error) {
    res.status(500).send("Error al agregar docente: " + error.message);
  }
};

exports.updateDocente = async (req, res) => {
  try {
    const { id } = req.params;
    const datos = req.body;
    await db.collection("docentes").doc(id).set(datos, { merge: true });
    res.json({ mensaje: "Docente actualizado" });
  } catch (error) {
    res.status(500).send("Error al actualizar docente: " + error.message);
  }
};

exports.deleteDocente = async (req, res) => {
  try {
    const { id } = req.params;
    await db.collection("docentes").doc(id).delete();
    res.json({ mensaje: "Docente eliminado" });
  } catch (error) {
    res.status(500).send("Error al eliminar docente: " + error.message);
  }
};