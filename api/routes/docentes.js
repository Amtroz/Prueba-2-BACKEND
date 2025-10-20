const express = require("express");
const router = express.Router();
const docentesController = require("../controllers/docentesController");

// GET /
router.get("/", docentesController.getDocentes);
// GET /:id
router.get("/:id", docentesController.getDocenteById);
// POST /
router.post("/", docentesController.addDocente);
// PUT /:id
router.put("/:id", docentesController.updateDocente);
// DELETE /:id
router.delete("/:id", docentesController.deleteDocente);

module.exports = router;