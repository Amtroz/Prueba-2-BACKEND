const express = require("express");
const router = express.Router();
const prestamosController = require("../controllers/prestamosController");

// GET /
router.get("/", prestamosController.getPrestamos);
// GET /:id
router.get("/:id", prestamosController.getPrestamoById);
// POST /
router.post("/", prestamosController.addPrestamo);
// PUT /:id
router.put("/:id", prestamosController.updatePrestamo);
// DELETE /:id
router.delete("/:id", prestamosController.deletePrestamo);

module.exports = router;