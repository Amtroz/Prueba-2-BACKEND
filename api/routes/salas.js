const express = require("express");
const router = express.Router();
const salasController = require("../controllers/salasController");

// GET /
router.get("/", salasController.getSalas);
// GET /:id
router.get("/:id", salasController.getSalaById);
// POST /
router.post("/", salasController.addSala);
// PUT /:id
router.put("/:id", salasController.updateSala);
// DELETE /:id
router.delete("/:id", salasController.deleteSala);

module.exports = router;