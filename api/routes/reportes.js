const express = require("express");
const router = express.Router();
const reportesController = require("../controllers/reportesController");

// GET /
router.get("/", reportesController.getReportes);
// GET /:id
router.get("/:id", reportesController.getReporteById);
// POST /
router.post("/", reportesController.addReporte);
// PUT /:id
router.put("/:id", reportesController.updateReporte);
// DELETE /:id
router.delete("/:id", reportesController.deleteReporte);

module.exports = router;