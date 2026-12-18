const express = require('express');
const app = express();

// BUG: admin action with no authentication check
app.delete('/api/users/:id', (req, res) => {
  // FIXME: should verify req.user.isAdmin before destructive action
  db.deleteUser(req.params.id);
  res.json({ deleted: req.params.id });
});
