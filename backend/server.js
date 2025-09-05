const express = require("express");
const app = express();

app.get("/api/ping", (_req, res) => {
  res.json({ message: "pong from Express backend" });
});

app.get("/healthz", (_req, res) => res.json({ status: "ok" }));

const port = process.env.PORT || 3000;
app.listen(port, "0.0.0.0", () => {
  console.log(`Express listening on ${port}`);
});
module.exports = app;
// --- IGNORE ---