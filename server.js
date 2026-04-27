const express = require('express');
const http = require('http');
const socketIo = require('socket.io');
const cors = require('cors');

const app = express();
const server = http.createServer(app);
const io = socketIo(server, {
  cors: {
    origin: ["http://localhost:3000", "http://127.0.0.1:3000"],
    methods: ["GET", "POST"]
  }
});

app.use(cors());
app.use(express.json());

io.on('connection', (socket) => {
  console.log('User connected:', socket.id);

  socket.on('join', (userId) => {
    socket.join(`user_${userId}`);
    console.log(`User ${userId} joined room`);
  });

  socket.on('booking_request', (data) => {
    io.to(`user_${data.mentorId}`).emit('notification', {
      type: 'booking_request',
      title: 'New Booking Request',
      message: `You have a new booking request from ${data.studentName}`,
      data: data
    });
  });

  socket.on('booking_confirmed', (data) => {
    io.to(`user_${data.studentId}`).emit('notification', {
      type: 'booking_confirmed',
      title: 'Booking Confirmed',
      message: `Your booking with ${data.mentorName} has been confirmed`,
      data: data
    });
  });

  socket.on('disconnect', () => {
    console.log('User disconnected:', socket.id);
  });
});

const PORT = process.env.PORT || 3001;
server.listen(PORT, () => {
  console.log(`Real-time server running on port ${PORT}`);
});