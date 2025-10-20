const db = require("../config/firebase");

exports.getEstudiantes = async (req, res) => {
  try {
    const snapshot = await db.collection("estudiantes").get();
    const arr = [];
    snapshot.forEach(doc => arr.push({ id: doc.id, ...doc.data() }));
    res.status(200).json(arr);
  } catch (error) {
    res.status(500).send("Error al obtener estudiantes: " + error.message);
  }
};

exports.getEstudianteById = async (req, res) => {
  try {
    const { id } = req.params;
    const doc = await db.collection("estudiantes").doc(id).get();
    if (!doc.exists) return res.status(404).json({ error: "Estudiante no encontrado" });
    res.status(200).json({ id: doc.id, ...doc.data() });
  } catch (error) {
    res.status(500).send("Error al obtener estudiante: " + error.message);
  }
};

exports.addEstudiante = async (req, res) => {
  try {
    const nuevo = req.body;
    const ref = await db.collection("estudiantes").add(nuevo);
    res.status(201).json({ id: ref.id });
  } catch (error) {
    res.status(500).send("Error al agregar estudiante: " + error.message);
  }
};

exports.updateEstudiante = async (req, res) => {
  try {
    const { id } = req.params;
    const datos = req.body;
    await db.collection("estudiantes").doc(id).set(datos, { merge: true });
    res.json({ mensaje: "Estudiante actualizado" });
  } catch (error) {
    res.status(500).send("Error al actualizar estudiante: " + error.message);
  }
};

exports.deleteEstudiante = async (req, res) => {
  try {
    const { id } = req.params;
    await db.collection("estudiantes").doc(id).delete();
    res.json({ mensaje: "Estudiante eliminado" });
  } catch (error) {
    res.status(500).send("Error al eliminar estudiante: " + error.message);
  }
};