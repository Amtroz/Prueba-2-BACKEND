const express = require("express");
const cors = require("cors");
const morgan = require("morgan");
require("dotenv").config();

const authKey = require("./middleware/authKey");
const materialesRouter = require("./routes/materiales");
const salasRouter = require("./routes/salas");
const prestamosRouter = require("./routes/prestamos");
const docentesRouter = require("./routes/docentes");
const estudiantesRouter = require("./routes/estudiantes");
const reportesRouter = require("./routes/reportes");

const app = express();

app.use(cors());
app.use(express.json());
app.use(morgan("dev"));

// Health
app.get("/", (_req, res) => {
  res.json({
    mensaje: "API Inventario Escolar (Rentar style)",
    rutas: [
      "/api/v1/materiales",
      "/api/v1/salas",
      "/api/v1/prestamos",
      "/api/v1/docentes",
      "/api/v1/estudiantes",
      "/api/v1/reportes"
    ]
  });
});

// Enforce API key
app.use(authKey);

// Routers
app.use("/api/v1/materiales", materialesRouter);
app.use("/api/v1/salas", salasRouter);
app.use("/api/v1/prestamos", prestamosRouter);
app.use("/api/v1/docentes", docentesRouter);
app.use("/api/v1/estudiantes", estudiantesRouter);
app.use("/api/v1/reportes", reportesRouter);

const PORT = process.env.PORT || 4000;
app.listen(PORT, () => {
  console.log(`Servidor corriendo en puerto ${PORT}`);
});