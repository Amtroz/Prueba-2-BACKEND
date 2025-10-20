const express = require("express");
const router = express.Router();
const estudiantesController = require("../controllers/estudiantesController");

// GET /
router.get("/", estudiantesController.getEstudiantes);
// GET /:id
router.get("/:id", estudiantesController.getEstudianteById);
// POST /
router.post("/", estudiantesController.addEstudiante);
// PUT /:id
router.put("/:id", estudiantesController.updateEstudiante);
// DELETE /:id
router.delete("/:id", estudiantesController.deleteEstudiante);

module.exports = router;