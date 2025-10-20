const db = require("../config/firebase");

exports.getMateriales = async (req, res) => {
  try {
    const snapshot = await db.collection("materiales").get();
    const arr = [];
    snapshot.forEach(doc => arr.push({ id: doc.id, ...doc.data() }));
    res.status(200).json(arr);
  } catch (error) {
    res.status(500).send("Error al obtener materiales: " + error.message);
  }
};

exports.getMaterialById = async (req, res) => {
  try {
    const { id } = req.params;
    const doc = await db.collection("materiales").doc(id).get();
    if (!doc.exists) return res.status(404).json({ error: "Material no encontrado" });
    res.status(200).json({ id: doc.id, ...doc.data() });
  } catch (error) {
    res.status(500).send("Error al obtener material: " + error.message);
  }
};

exports.addMaterial = async (req, res) => {
  try {
    const nuevo = req.body;
    const ref = await db.collection("materiales").add(nuevo);
    res.status(201).json({ id: ref.id });
  } catch (error) {
    res.status(500).send("Error al agregar material: " + error.message);
  }
};

exports.updateMaterial = async (req, res) => {
  try {
    const { id } = req.params;
    const datos = req.body;
    await db.collection("materiales").doc(id).set(datos, { merge: true });
    res.json({ mensaje: "Material actualizado" });
  } catch (error) {
    res.status(500).send("Error al actualizar material: " + error.message);
  }
};

exports.deleteMaterial = async (req, res) => {
  try {
    const { id } = req.params;
    await db.collection("materiales").doc(id).delete();
    res.json({ mensaje: "Material eliminado" });
  } catch (error) {
    res.status(500).send("Error al eliminar material: " + error.message);
  }
};