const express = require("express");
const router = express.Router();
const materialesController = require("../controllers/materialesController");

// GET /
router.get("/", materialesController.getMateriales);
// GET /:id
router.get("/:id", materialesController.getMaterialById);
// POST /
router.post("/", materialesController.addMaterial);
// PUT /:id
router.put("/:id", materialesController.updateMaterial);
// DELETE /:id
router.delete("/:id", materialesController.deleteMaterial);

module.exports = router;