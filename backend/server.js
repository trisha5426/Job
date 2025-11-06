const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
require('dotenv').config({ path: '../.env' }); // Adjust path to find .env file at project root

const app = express();
const PORT = process.env.PORT || 5000;
const MONGO_URI = process.env.MONGODB_URI;

// Middleware
app.use(cors()); // Allows frontend (http://127.0.0.1:5500 or Vercel) to talk to the backend (http://127.0.0.1:5000)
app.use(express.json()); // Parses incoming JSON requests

// Database Connection
mongoose.connect(MONGO_URI)
  .then(() => console.log('MongoDB successfully connected'))
  .catch(err => console.log('MongoDB connection error:', err));

// Routes
const jobRoutes = require('./routes/jobRoutes');
app.use('/jobs', jobRoutes); // All /jobs requests go to jobRoutes

// Default health check route
app.get('/', (req, res) => {
  res.send('Job Portal API is running!');
});

// Start Server
app.listen(PORT, () => {
  console.log(`Server listening on port ${PORT}`);
});